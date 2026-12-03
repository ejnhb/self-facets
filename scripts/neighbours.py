#!/usr/bin/env python3
"""Place a paper or a claim among the other papers' claims, with no question posed.

Usage:
    python scripts/neighbours.py <source id | claim id> [--top N] [--out FILE]

Reads the built database (run scripts/build.py first) and prints a Markdown view. For each claim of the paper (or the
one claim), it lists claims from *other* papers that bear on it:

- **same effect, same target**: the claim reports the effect of the same varied variable (`effect_of`) and the two
  studies share a construct or a report target;
- **same effect**: the same varied variable only;
- **same target**: no shared variable, but the studies share both a construct and a report target.

When both claims report an effect of the shared variable, the line says how their results relate, from
`effect_presence` and `effect_direction`:
- **same direction** or **opposite direction**: both found an effect, and both say which way. Where both claims also
  say which way is better, direction means advantage (improves or worsens);
- **both find an effect**: both present, at most one says which way;
- **both find none**;
- **effect against none**: one found an effect, the other found none;
- **unclear**: mixed, inconclusive, or not coded.

These are read only on the same variable, and the outcome measured may still differ, so a relation is a pointer, not
a finding. That's why the paper summary counts only the **same effect, same target** tier. Within a tier, neighbours
are ranked by shared facets: the facet values the two studies have in common, not counting `unspecified`,
`not_applicable` or `not_yet_coded`. Each line also names the key facets on which the studies differ outright. Check
those before reading a relation as agreement.

For a paper, a summary at the top ranks the other papers by how many of its claims they neighbour. Claims whose
neighbours come out the same are shown as one block. Each claim shows at most two neighbours from any one
paper while other papers are nearby, so one paper can't fill the list.

This is a build-time view on request, for placing a paper without posing a question. It isn't a stance: neighbours
are what a question poser might look at, not evidence for anything until linked. Coders never need to run it.
"""

import argparse
import sqlite3
import sys
from collections import defaultdict

from _load import ROOT

DB = ROOT / "build" / "self-facets.sqlite"
BLANK = {"unspecified", "not_applicable", "not_yet_coded"}
TARGET_FACETS = ("construct", "report_target")
KEY_FACETS = ("construct", "report_target", "object_of_study", "self_sense", "elicitation", "validated_against",
              "comparison", "evidence")
TIERS = ("same effect, same target", "same effect", "same target")
PER_PAPER = 2  # most neighbours shown from one paper per claim


def load(db):
    facets = defaultdict(lambda: defaultdict(set))  # study -> facet -> values (informative only)
    for study, facet, value in db.execute("SELECT study, facet, value FROM study_facets"):
        if value not in BLANK:
            facets[study][facet].add(value)
    claims = {}
    for cid, source, study, statement in db.execute("SELECT id, source, study, statement FROM claims"):
        claims[cid] = {"id": cid, "source": source, "study": study, "statement": statement or "", "effects": set(),
                       "presence": None, "direction": None, "better": None}
    for cid, var in db.execute("SELECT claim, variable FROM claim_effects"):
        claims[cid]["effects"].add(var)
    for cid, pres, direction, better in db.execute(
            "SELECT claim, effect_presence, effect_direction, better FROM claim_results"):
        claims[cid].update(presence=pres, direction=direction, better=better)
    return facets, claims


def shared_count(a, b):
    return sum(len(a[f] & b[f]) for f in a if f in b)


def differs(a, b):
    """Key facets where both studies have informative values and none in common."""
    return [f for f in KEY_FACETS if a.get(f) and b.get(f) and not (a[f] & b[f])]


def relation(c, d):
    """How two claims' effects on a shared variable relate (see the module docstring)."""
    pc, pd = c["presence"], d["presence"]
    if not (pc and pd) or {pc, pd} & {"mixed", "inconclusive"}:
        return "unclear"
    if pc != pd:
        return "effect against none"
    if pc == "absent":
        return "both find none"
    dc, dd = c["direction"], d["direction"]
    if not dc or not dd or "non_monotonic" in (dc, dd):
        return "both find an effect"
    if c["better"] in ("higher", "lower") and d["better"] in ("higher", "lower"):
        dc = (dc == "increases") == (c["better"] == "higher")
        dd = (dd == "increases") == (d["better"] == "higher")
    return "same direction" if dc == dd else "opposite direction"


def neighbours_of(c, facets, claims):
    fc = facets[c["study"]]
    out = []
    for d in claims.values():
        if d["source"] == c["source"]:
            continue
        fd = facets[d["study"]]
        same_var = c["effects"] & d["effects"]
        shared_target = {f for f in TARGET_FACETS if fc.get(f, set()) & fd.get(f, set())}
        if same_var and shared_target:
            tier = 0
        elif same_var:
            tier = 1
        elif shared_target == set(TARGET_FACETS):
            tier = 2
        else:
            continue
        out.append({"claim": d, "tier": tier, "variables": sorted(same_var),
                    "relation": relation(c, d) if same_var else None,
                    "shared": shared_count(fc, fd), "differs": differs(fc, fd)})
    out.sort(key=lambda n: (n["tier"], -n["shared"], n["claim"]["id"]))
    return out


def pick(ns, top, per_paper=PER_PAPER):
    """The best `top` neighbours, at most `per_paper` from any one paper while others are left, so one paper
    can't fill the list. If too few papers are nearby, the rest are filled from the best remaining. Kept in rank
    order."""
    first, seen = [], defaultdict(int)
    for n in ns:
        if seen[n["claim"]["source"]] < per_paper:
            first.append(n)
            seen[n["claim"]["source"]] += 1
    chosen = first[:top]
    if len(chosen) < top:
        ids = {id(n) for n in chosen}
        chosen += [n for n in ns if id(n) not in ids][: top - len(chosen)]
    return sorted(chosen, key=ns.index)


def short(text, n=160):
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def render(target, focal, facets, claims, top):
    lines = [f"# Neighbours of {target}", ""]
    computed = [(c, neighbours_of(c, facets, claims)) for c in focal]
    if len(focal) > 1:
        lines += [f"{len(focal)} claims. For each, up to {top} claims from other papers, best first. Relations are "
                  "pointers, not findings (see `scripts/neighbours.py`).", ""]
        by_paper = defaultdict(lambda: {"claims": set(), "close": set(), "same": 0, "against": 0})
        for c, ns in computed:
            for n in ns:
                p = by_paper[n["claim"]["source"]]
                p["claims"].add(c["id"])
                if n["tier"] == 0:
                    p["close"].add(c["id"])
                    if n["relation"] in ("same direction", "both find an effect", "both find none"):
                        p["same"] += 1
                    elif n["relation"] in ("opposite direction", "effect against none"):
                        p["against"] += 1
        if by_paper:
            lines += ["## Papers nearby", "",
                      "Counts of this paper's claims each other paper neighbours, and, in the closest tier (same "
                      "effect, same target), how many claim pairs go the same way or the other way.", "",
                      "| paper | claims neighboured | in the closest tier | pairs same way | pairs other way |",
                      "|---|---|---|---|---|"]
            for src, p in sorted(by_paper.items(), key=lambda kv: (-len(kv[1]["close"]), -len(kv[1]["claims"]), kv[0])):
                lines.append(f"| {src} | {len(p['claims'])} | {len(p['close'])} | {p['same']} | {p['against']} |")
            lines.append("")
    # Claims with the same shown neighbours (ids and relations) form one block.
    blocks = []
    for c, ns in computed:
        key = tuple((n["claim"]["id"], n["relation"]) for n in pick(ns, top)) + (len(ns),)
        if blocks and blocks[-1][0] == key and blocks[-1][1][0]["study"] == c["study"]:
            blocks[-1][1].append(c)
        else:
            blocks.append((key, [c], ns))
    for _, group, ns in blocks:
        if len(group) == 1:
            c = group[0]
            effect = ", ".join(sorted(c["effects"])) or "none"
            result = " ".join(x for x in (c["presence"], c["direction"]) if x) or "no effect coded"
            lines += [f"## {c['id']}", "", short(c["statement"], 300), "",
                      f"Study `{c['study']}`. Effect of: {effect} ({result}).", ""]
        else:
            lines += [f"## {group[0]['id']} and {len(group) - 1} more with the same neighbours", ""]
            lines += [f"- `{c['id']}`: {short(c['statement'], 140)}" for c in group]
            lines += ["", f"Study `{group[0]['study']}`.", ""]
        if not ns:
            lines += ["No neighbours in other papers.", ""]
            continue
        counts = defaultdict(int)
        for n in ns:
            counts[TIERS[n["tier"]]] += 1
        lines.append("Neighbours: " + "; ".join(f"{counts[t]} {t}" for t in TIERS if counts[t]) +
                     (f". Showing {top}, at most {PER_PAPER} per paper where others are nearby." if len(ns) > top else "."))
        lines.append("")
        for n in pick(ns, top):
            d = n["claim"]
            mark = f": **{n['relation']}**" if n["relation"] else ""
            via = f" on {', '.join(n['variables'])}" if n["variables"] else ""
            diff = f"; differs on {', '.join(n['differs'])}" if n["differs"] else ""
            lines.append(f"- `{d['id']}` ({TIERS[n['tier']]}{via}{mark}), {n['shared']} shared facets{diff}. "
                         f"{short(d['statement'])}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("target", help="a source id (sources/<id>.yaml) or a claim id (<source id>.cN)")
    ap.add_argument("--top", type=int, default=5, help="neighbours shown per claim (default 5)")
    ap.add_argument("--out", help="write the Markdown here instead of printing it")
    args = ap.parse_args()
    if not DB.exists():
        print("No database yet. Run: python scripts/build.py")
        return 1
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    try:
        facets, claims = load(db)
    except sqlite3.OperationalError as e:
        print(f"The database is from an older build ({e}). Run: python scripts/build.py")
        return 1
    if args.target in claims:
        focal = [claims[args.target]]
    else:
        focal = sorted((c for c in claims.values() if c["source"] == args.target),
                       key=lambda c: int(c["id"].rsplit(".c", 1)[1]) if c["id"].rsplit(".c", 1)[1].isdigit() else 0)
    if not focal:
        print(f"No source or claim called {args.target!r}.")
        return 1
    text = render(args.target, focal, facets, claims, args.top)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
