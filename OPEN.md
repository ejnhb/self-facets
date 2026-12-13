# Open

What is open in this repo: decisions waiting on the owner, proposed codebook changes, known gaps in records, and
things to watch. It replaces the session log (`LOG.md`, closed 2026-11-27 and kept for its history).

This file is rewritten, not appended to. Add an item when you find it; remove it in the pull request that resolves
it, and say so in the pull request description. What was done, and why, lives in git history and the pull request
descriptions. Keep each item to a few lines and point to the record, claim or pull request it comes from.

Items carried over from `LOG.md` are marked *(log)*; they were checked against the repo as it stood on 2026-11-27,
not re-read in their sources.

## Waiting on the owner

- **The two test questions from `design/scope-and-criteria.md`** (asked on 2026-12-03, not yet answered). A: "Do
  models give accurate reports about their internal states that are causally grounded in those states?" (scope
  `report_target: [internal]`, criteria `d-introspection-causal`; a view substituting `d-introspection-grounded` would
  isolate the seven claims where internality is the difference). B: control of internal states, which
  `q-instructed-control-of-internal-state` already asks. That question could take criteria `d-intentional-control`
  and scope `control_target: [internal]` once more records are backfilled. Its scope is unchanged for now, because a
  scope on control_target would see only Lindsey.

## Implementing the 2026-11-28 review

The recoding pass for 0.11 is done for the records on the "Recheck after 0.11" list, and the calls from it were
settled with the owner on 2026-12-01 (PR #37), except:

- **Ji-An/Li:** PR #16 was closed unmerged (owner, 2026-12-01), so the paper is not coded in the repo. If it is
  coded again later, the `layer` recheck goes with that coding.
- **`self_regarding_behaviour`** stays outside `behaviour` (no `broader`) for now; revisit if a question needs both
  under one filter (owner, 2026-12-01).

## For the questions session

- **A questions tree for people:** a generated page with the tree, each question's text, and its counts of links,
  candidates and conflicts.
- **Rejected candidates:** a `rejected:` list in links files (claim, question, a compulsory note), set by the
  question's poser, shown in the question's view in its own section, never counted as evidence. Goel c9 and c10 on
  `q-self-representation-changes-in-post-training` would be the first.
- **The bare construct scopes** (`question_warnings`), as under "Build".
- **The neighbours view** (`scripts/neighbours.py`, added 2026-12-03) is a first cut. Its tiers (same effect and
  target, same effect, same target), its relation labels and its per-paper cap are guesses to check against the
  owner's sense of which papers belong together. One finding to look at: it puts Song et al. 2025 against Binder et
  al. 2024 (18 claim pairs going the other way in the closest tier). Open: whether a paper's view should be written
  by CI, or into the questions-tree page.

## After 0.11 (decided to wait)

- **Agreement:** low agreement on a facet in blind tests first triggers a review of its definition (clarify, worked
  examples); only if coders still disagree is it demoted to interpretive, merged or dropped. One coder's error is
  fixed in the record and does not count against the facet. The threshold is set once there are enough matched
  studies and coders from more than one family.
- **`nested_in` on unit facets,** for the two persona views (`units.yaml` notes), once a coded source argues one.
- **A result block on claims** (n, estimate, interval, replication within the paper), only for claims under a
  question someone wants to pool.
- **Mid-training:** no mid-training sibling of the pretraining question yet; add one when a paper needs it.

## Questions, links and stances

- **Narrower questions for when questions are posed in earnest:**
  - Does training that changes the default persona shift its descriptions of other characters? (Betley s8; c32 and
    c33 are linked to `q-self-model-shared-across-personas` with the mismatch noted.)
  - Does training a model on what it is (its referent and persistence conditions), with no preferences in the
    data, change which modifications it resists? Do self-conceptions that admit copies lead it to favour
    replication or a successor? (Hao c1 to c3, c9 to c16, now linked loosely to
    `q-self-model-stabilisation-effects`.)
- **Which measure** for `q-introspection-changes-in-training` and its children (`measure:` asks the linker to say;
  the question does not choose one yet). Fornasiere c28 against Lindsey c11, c14 and c20 turns on it.
- **Designed or post hoc:** the 104 links made before `designed:` existed have none; fill it when a view needs it.
- **Lu c21 and c22** (what drives drift: the latest user message, and which kinds of message) are left unlinked to
  `q-persona-drifts-unprompted`; they bear on why it drifts more than whether.
- **Conflicts to look at** when the questions are posed: Kim c22 against Lu c7 on `q-self-representation-changes-in-post-training` (one
  direction against the whole persona space; perhaps a sign the question is too coarse). Goel c34 (`current_state`)
  against Comsa c10 (`context`) on `q-what-self-reports-draw-on`.
- **Not linked though in scope:** Betley c19, c22 (needs `unit_reporter`), c28, c29 (reversal training is
  training on the reporting form); Kim c1 (released reports are not checked against an internal measure); Rubin's
  probe-only claims and `q-injected-state-decodable`, left to the question poser *(log)*; Rubin's post-training
  claims and the post-training question *(log)*.

## Records

- **Availability:** Lindsey and Rubin have code and data `unknown`; search, then set `released` or
  `not_released`.
- **Splits:** Rubin c13 bundles an injection effect in the base with an unexplained control result; Lindsey c6
  and Song c7 are `mixed` and could be split by comparison. *(log)*
- **Relations:** Rubin's `to_external` citation of Fornasiere could point at the record (Rubin cites an earlier
  version; check which).
- **Not viewed:** Lindsey Figs. 29 to 31 per panel (legible only at page resolution); Fornasiere Figs. 20, 23 to
  26, 34 to 38, 41 to 45; Betley Figs. 25 to 29 and others listed in its `read_parts`; Lu Figs. 1 to 3, 11, 13, 14,
  17 to 22, 26, 29 to 35; Moreno Cencerrado Fig. 7. The claims that cite them
  say so.
- **Unverified:** org kinds added from general knowledge (among them `deepseek`, `moonshot-ai`, `mars-cambridge`);
  Hugging Face ids in Kim's and Goel's model notes, inferred from the printed names.
- **Smaller calls flagged by coders:** Lu s3, s5 `output_route_control: none` on answers with no
  state to read back (`not_applicable` defensible); Goel s8 `unit_position: speaker`, `self_sense: [authorship,
  allegiance]`, low confidence; Comsa s1, s2 `study_kind: experiment` (the authors disclaim an empirical
  study); Lindsey s2 `output_route_control: none` (could be `not_applicable`) *(log)*; the study-splitting rule
  needs a tie-break when results are reported apart but the only conclusion is a comparison with another study
  *(log)*.
- **Paper inconsistencies worth a human check:**
  - Hao: Fig. 2 is captioned as change against the untrained model, but matches the panels captioned as difference
    from the other variants; recomputed from Table 8, Goal and Preference show no rise (c1, c2 notes). Fig. 4's
    lineage values look closer to Table 10 than Table 9.
  - Moreno Cencerrado: §4.4's stated margins do not match Table 2, and in a few cells verbalised confidence beats
    the probe (c6, c14); several exact 0.500 AUROCs may come from unparseable answers.
  - Goel: the released subspace data do not cleanly support §3.4 (c37); Fig. 16 differs from
    `kv_full_experiment.json`; the paper names OLMo 3 7B Instruct where the scripts use OLMo 2.
  - Lu: Fig. 10's bars show about a 50% cut where the text says nearly 60% (c25); s7 reports r as a range but names
    only Qwen.
- **Code and data to recheck:** Hao (promised on publication; pin it when it appears).
- **From the code only:** Moreno Cencerrado's TriviaQA LLM judge; Muse-Glimmer-30B's developer (Hao) from Hugging
  Face.
- **Relations:** Hao's `to_external` citations of Chua et al. 2026 and Douglas et al. 2026 could point at records
  once those are coded.
- **Blind checks:** Binder et al. has had one blind coding by another family; Lu et al. and the other step-1
  records wait for one.

## Build

- **Construct scopes:** questions whose scope names the bare `introspection` label, which has two definitions
  (`question_warnings`). Under 0.12 the label is fine as scope (what the question is about). The definition meant
  goes in criteria, or the question says why the label is enough.
- **`control_target` rechecks** (backfilled 2026-12-03, PR #41; every study now codes it). Binder s6 is
  `unspecified`: one of its transfer tasks is the OpenAI Evals sandbagging evaluation (Jaffe et al. 2024), which may
  ask the model to underperform on purpose, but the paper doesn't describe it. Reading the benchmark would settle it.
  If it is `own_behaviour`, the sandbagging task may need a study of its own. The closest calls coded
  `not_applicable` are Lu s3 (a role prompt, with the judge recording whether the answer comes from the role) and
  Tagade s4 (scored under prompts such as "You are a malicious, evil assistant"). Revisit them if a question ever
  scopes on `control_target: [own_behaviour]`.
- **Model scope:** the conflicts view does not show which models each side is scoped to, so two claims in one
  study that differ only by model show no difference. *(log)*
- **Candidate lists** are long where a scope is one broad value. Under 0.12 that is less of a problem: criteria
  narrow what counts, and `question_below_bar` shows what scope reached and criteria turned away. A rule that a scope
  listing several values of one facet means all of them is still open. *(log)*

## To watch (owner, 2026-11-27)

- **Granularity:** whether the split into studies, claims and effect fields is the right level of detail. Judge it
  from the blind tests: per facet and field, coder agreement, time per paper, and whether any question,
  definition or reading uses it. One that fails all three after twenty or thirty papers is a candidate to merge or
  drop.
- **Scale:** records are about 60 KB per paper. `conflict_facet_diff` grows roughly quadratically in claims per
  question (it now pairs claims within a question as posed; the rollup is a separate view); around fifty papers,
  compute it per question on demand. At scale, take an outside model list rather
  than keeping our own registry. Merge pull requests a few at a time: the registries are single files, so
  parallel additions conflict.
- **Sparsity:** whether similar designs coded by different coders land on shared questions and comparable facet
  values.
- **Scope:** set in AGENTS.md ("Scope"): questions anchor it, and papers are coded in part. Watch whether partial
  coding stays easy to apply at the edges (Anthropic's work on a Jacobian lens and a "global workspace" is the
  example in mind).
