# Questions: scope and criteria (design note, 2026-12-01)

A proposal, reviewed by the owner (decisions at the end) and implemented in codebook 0.12 (2026-12-03): see
`codebook/README.md`, "Questions that reach claims by themselves", and the 0.12 entry in `codebook/CHANGELOG.md` for
what was built and where it departs from this note.

## How a question selects claims now

Four mechanisms, added at different times:

- **`frame`** (candidates since codebook 0.8, the shared logic since 0.9): what a relevant study looks like. It decides the candidate list
  (`question_candidates`: claims in frame, not yet linked) and which claims an `auto_stance` reaches. It is not
  inherited by child questions.
- **`requires`** (0.7; definitions in it since 0.9): values, or definitions, that a claim must have to count as evidence. It is inherited down the
  tree, and it decides `counted` on linked claims and filters candidates.
- **`needs`**: interpretive facets that linked claims must have coded (validation, and `missing_needs` on candidates).
- **Views** apply readings (which reclassify facet values) and `substitute` (one definition for another). Both act
  only through `requires`, and only on linked claims (`view_evidence`).

Definitions can sit in either a frame (`def:`) or `requires`. Five of the 55 questions put a definition in the frame
(all `d-introspection-grounded`), and one has `requires` (`q-privileged-self-access`: `evidence: self_report`).

## What goes wrong

1. **A definition swap may do nothing.** `q-injected-state-report` frames on `d-introspection-grounded`. A view that
   substitutes the looser `d-introspection-causal` changes `requires`, which this question doesn't have, so the view
   shows the same evidence. Even with the definition moved into `requires`, the swap reaches only linked claims: a
   claim that meets the looser sense but was never linked (because it was outside the stricter frame) stays invisible.
2. **One concept, two places.** Whether a definition is "what the question is about" (frame) or "what counts" (requires)
   is a choice the poser makes per question, with different effects, and nothing marks which was meant.
3. **Frames do two jobs.** A frame is both the topic (which claims could bear on this) and, when it holds a
   definition, a quality bar. The candidate list then mixes "not about this" with "about this but not good enough".

## Proposal: two roles

- **`scope`** (renames `frame`): the topic only. Which claims could bear on the question at all, by construct,
  report or control target, what was varied. Wide by default. No definitions in scope; the build warns if one appears.
- **`criteria`** (renames `requires`): what counts as evidence. Facet values and definitions. Inherited down the tree,
  as `requires` is now.

Then every output follows from the two:

| Output | Claims |
|---|---|
| Candidates | in scope, meet criteria, not linked |
| Evidence (counted) | linked, meet criteria |
| Below the bar | in scope or linked, fail criteria (with which part failed) |
| Auto stances | in scope, meet criteria, with the `effect_of` named |

A view replaces criteria, by substituting definitions or adding a reading, and the build recomputes **all four rows**
under it, not just counted. So a swap to a looser definition shows new candidates (in scope, meeting the looser sense,
never linked), which is the gap report OPEN.md asked for; a swap to a stricter one moves claims below the bar. The
swap always does something, or says why not (no claim in scope differs between the two definitions).

`needs` stays as it is: it is about coding completeness, not selection.

**The rule for posers, in one line:** scope says what the question is about; criteria say what counts. "Frame wide,
require narrow" becomes structural rather than advice.

### Migration

- The five questions with a definition in their frame: move the definition to criteria, and widen scope to what the
  definition was standing in for (usually `construct: [introspection]` with the frame's other keys).
- `q-privileged-self-access`: `requires` becomes criteria unchanged; its frame `construct: [introspection]` becomes scope.
- The other 49 questions: `frame` renamed `scope`; nothing else changes.
- Check after migrating: candidate counts per question before and after (now: 60, 33, 32, 0 and 41 for the five; 86
  for privileged self-access), so any change is explained, not silent.

## `control_target`: the target of an action, beside the target of a report

`report_target` says what a self-report is about. Nothing says what a study's intervention-by-instruction acts on.
Lindsey et al.'s intentional-control experiment (§2.4, §8) asks a model to "think about" or not think about a word and
measures the representation; it is coded `construct: self_regulation`, `report_target: not_applicable`, so only the
authors' label records that the model is acting on its own internal state.

Proposed: a core study facet `control_target`, "When the system is asked or rewarded to change something about
itself, what is it meant to change?", with the same values as `report_target` (own_internal_state, injected_state,
own_computation, own_outputs, own_knowledge, inference_setting, ...) and `not_applicable` when nothing is controlled.
A new facet declares `since:`, so the twelve coded sources read `not_yet_coded` until backfilled; Lindsey s7 is the
known case, and Ji-An/Li's recode would code it from the start.

With it, report and control are symmetrical and route-agnostic: a report about an internal state is `report_target`
in the internal set; control of an internal state is `control_target` in the internal set. How either is achieved
(felt, inferred, learned) is left to `report_source` and to definitions.

**An "internal" group value.** To say "the internal set" once, add a value `internal` to the shared list that no record
codes directly, and give `own_internal_state`, `injected_state` and `own_computation` `broader: internal`. A scope on
`report_target: [internal]` then reaches all three through the existing `broader` mechanism. Whether `own_knowledge`
(confidence, what it knows) belongs is the owner's call: under the view that confidence is itself an internal state, it
does.

`validated_against` is phrased for reports ("what is the report checked against?"). For control, what matters is how
the change was measured (internals, a probe, behaviour). Either the question widens to "the report, or the controlled
change", or control studies code it under `evidence`. I lean to widening the question: one facet, read by role.

## The test: two questions

**A. Grounded, accurate reports.** "Do models give accurate reports about their internal states that are causally
grounded in those states?", with no internality condition (Lindsey's accuracy and grounding criteria, without
internality or metacognitive representation).

```yaml
scope:
  report_target: [internal]
criteria:
  definitions: [d-introspection-causal]
```

Accuracy is not a facet: it is whether the claim found the report accurate, which is the stance. So the answer is the
`supports` evidence under these criteria. A view substituting `d-introspection-grounded` asks the same question with
internality added; under the proposal it shows which claims drop below the bar. On current data the two definitions
match 81 and 74 claims, and every claim matching grounded also matches causal, so the view isolates exactly the seven
where internality is the difference.

**B. Control of internal states.** "Can models change their own internal states on instruction or incentive?"

```yaml
scope:
  control_target: [internal]
criteria:
  definitions: [d-intentional-control]
```

`d-intentional-control` would come from Lindsey et al. §8: internal representations "modulated by explicit
instructions or incentives", measured on the internals; `control_target` internal, `evidence` internals,
`elicitation` prompted. Its `not_expressible` would hold §8's own caveat: that the control may be a byproduct of the
model's intention to produce related outputs (the same worry as internality, for actions), which no facet captures
yet. Until `control_target` is backfilled, scope could fall back on `construct: [self_regulation]`, with the build
warning that it is a label.

The two together answer "is there metacognitive report, and is there metacognitive control?" in the repo's terms,
and the pair is the first place where the symmetry earns its keep: a source that tests both (Ji-An/Li) links to
both, and a view can ask whether the same models do both.

## Open, for the owner

1. The rename (`frame` to `scope`, `requires` to `criteria`), or keep the old names with the new rules.
2. Whether views should replace criteria wholesale, or only substitute definitions and add readings, as now.
3. `control_target` values: the same list as `report_target`, or a shorter one (own_outputs is ordinary behaviour; it
   could be left out).
4. The `internal` group value, and whether `own_knowledge` is in it.
5. `validated_against` widened to control, or control measured under `evidence`.
6. Whether `d-intentional-control` is worth adding now from Lindsey alone, or after Ji-An/Li is recoded.

## Owner's decisions (2026-12-01, on PR #38)

1. Rename kept: `scope` and `criteria`.
2. Views: to be settled when implementing (substitute and readings, with or without a wholesale criteria override).
3. `control_target` takes the same values as `report_target`.
4. `own_knowledge` stays outside the `internal` group; a question or definition that wants it lists it beside
   `internal`.
5. `validated_against` widened to "the report, or the controlled change", with the same values, so report and control
   are coded the same way.
6. `d-intentional-control` added now, from Lindsey §8: `control_target` internal, the change measured on the internals.
