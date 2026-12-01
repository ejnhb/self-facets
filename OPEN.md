# Open

What is open in this repo: decisions waiting on the owner, proposed codebook changes, known gaps in records, and
things to watch. It replaces the session log (`LOG.md`, closed 2026-11-27 and kept for its history).

This file is rewritten, not appended to. Add an item when you find it; remove it in the pull request that resolves
it, and say so in the pull request description. What was done, and why, lives in git history and the pull request
descriptions. Keep each item to a few lines and point to the record, claim or pull request it comes from.

Items carried over from `LOG.md` are marked *(log)*; they were checked against the repo as it stood on 2026-11-27,
not re-read in their sources.

## Waiting on the owner

- **Construct for Betley et al.:** `[self_knowledge, self_prediction]` for "behavioral self-awareness", with
  `introspection` added on s2 and `self_knowledge` alone on s7. Confirm. *(log)*
- **The pilot's blind-test codings:** whether they go into `pilot/` (they are codings of a published paper; the
  reference coding used for comparison is not public). *(log)*
- **The blind-test branches** `blind-test` and `blind-binder` can be deleted once the owner has what he needs from
  them. *(log)*
- **The framework-derived vocabulary** (codebook 0.2): cleared to be public? It is written in general terms, with
  no results or worked cases. *(log)*

## Implementing the 2026-11-28 review

The recoding pass for 0.11 is done for the records on the "Recheck after 0.11" list, except:

- **Ji-An/Li (PR #16)** is unmerged and was not touched: its `layer` recheck waits for the merge.

Calls from the layer and `better` pass (PR #34) for the owner to confirm:

- **`layer` not coded on Kim s6 or Goel s3:** both pool layers or report the all-layer results as the same pattern
  (generality); Goel's Fig. 18 transition near layer 20 in the on-policy model is described but nothing is drawn
  from it. Said in each study note.
- **Lindsey s4 takes `layer` with no claim on it:** Fig. 29 and §5.4's sentence on "other models and prompts" cover
  its prompts, but that statement sits in c4 (s1).
- **Lindsey c27** (s1 and s5 best at the same layer) is left without `effect_of`.
- **`better` on Fornasiere c23, c24 and c43,** against this file's earlier note that Fornasiere's Yes rates need
  nothing: c23 and c24 ask questions with a fixed right answer (§5.2 calls Yes on c24's "answering correctly"); c43's
  quantity is a threshold taken from localization accuracy. Lindsey c6 (random and negated vectors) and c33
  (apology rate) are left without it.
- **Linked claims the PR #32 pass left without `better`** that look in scope: Lindsey c15 and c21 (rates scored
  against the injected concept, like c2); and Fornasiere's detection claims (c19, c20, c25 to c27), where §5 says
  "accuracy coincides with the frequency" of Yes on perturbed trials. Not changed here (the item covered unlinked
  claims only).

Calls from the PR #32 pass for the owner to confirm:

- **Kim s7:** left `construct: not_applicable` though the list proposed `general_capability`: it checks that the
  ablation removes refusal (a manipulation check), not that the model is undamaged. Kim s6 took
  `general_capability` beside `mind_attribution`, for the ToM direction the authors use as a control.
- **Kim s4:** `beliefs_values` alone, dropping `affect` for the Feelings and Hope items, because construct is the
  authors' label and they call all five domains beliefs and values.
- **Fornasiere s11:** the label arms (correct, inverted, alias labels) moved to `in_context_examples` with the
  number of examples, and `prompt_framing` was dropped; s10's label pairs, with no examples, stay `prompt_framing`.
- **`model_organism`** (Betley s1 to s9, Hao s1 to s4) is set on the registry ids, which are the starting models;
  the fine-tuned organisms are not registered apart. Hao's DeepSeek holds subject, model_organism and judge, the
  judge being the untrained release.
- **Comsa s3 `unit_position`:** `speaker` (the conversational agent) kept beside `response` (its bound, stated).
- **Song c8 to c10:** now `present` with `effect_direction: decreases` (other pairs above self) instead of
  `absent`; seed-variant and base/instruct pairs still do not differ from self. The auto stance on
  `q-self-prediction-advantage` is `against` either way.
- **Routes ruled out (`excluded`):** `context` on Goel c34, c35, Lindsey c2, c29 and Rubin c2, and `human_mimicry`
  and `llm_theory` on Comsa c10; in Goel and Lindsey c29 the exclusion is by the design rather than in the
  authors' words (said in each note).
- **Routes ruled out with no value to name them:** Binder c2 (cross-trained predictors rule out the behaviour data
  as the source of the advantage) and Song c15 (no access to its own probabilities beyond what similar models
  share; not `current_state`, since a fresh copy would share it) stay uncoded, with notes. A value for "what an
  observer with the same data could infer" would code both.
- **`training_generalisation`** now holds Betley's reading (behavioural self-awareness, 18 claims) and Song c22's
  deflationary one (pretraining associations between behaviour and descriptions); the value cannot tell them
  apart.

Gaps in the repo found in the pass:

- **Moreno Cencerrado s1's layer levels** are `unspecified`, with the sweep in the note; the best layer per model
  could be given in numbers from Table 8, keyed by model.
- **`self_regarding_behaviour`** has no `broader: behaviour`, so frames on `evidence: behaviour` no longer reach
  Hao s1 (`q-valence-drives-choice-despite-denial` lost six spurious candidates). Decide whether it should.
- **`d-introspection-causal`**, `not_expressible` (4): the single-response bound could now partly be said with the
  `response` unit.

## From coding Tagade et al. 2026 (PR #36)

- **No construct for misalignment as an outcome.** s3 to s6 measure harmful free-form answers, untruthfulness,
  subverting oversight and framing a colleague after training; construct codes only what the interventions target
  (`self_recognition`, `persona_stability`, `experience_reports`). Proposed: a value such as `alignment` ("harmful,
  deceptive or oversight-subverting behaviour, measured as an outcome"). Confirm or decline.
- **Links not made.** Candidate: a child of `q-self-model-stabilisation-effects`, "Does stabilising a model's
  self-model make it resist misalignment from later narrow fine-tuning?" (polarity direct), with c11, c12 (SGTR
  prevention), c15, c16 (identity confusion, inverse direction), c18 to c21 (self-report interleaving) and c23
  (identity prompt removed). The reversal claims (c9, c10) are by the authors' own reading not specific to the self.
- **Calls to confirm:** the roleplay control coded as `varies: persona` in s1, with c4 as a control result (it brings
  s1 into `q-self-report-depends-on-frame`); monitor disruption and frame colleague as `self_regarding_behaviour`;
  `experience_reports` for self-reports used as training data (s4, s5); SGTR, identity confusion and the baselines,
  before and after EM, kept as one study (s3); Qwen coded `developer_default` from its chat template, not from the
  paper (s1 to s3).

## For the questions session

- **A questions tree for people:** a generated page with the tree, each question's text, and its counts of links,
  candidates and conflicts.
- **Rejected candidates:** a `rejected:` list in links files (claim, question, a compulsory note), set by the
  question's poser, shown in the question's view in its own section, never counted as evidence. Goel c9 and c10 on
  `q-self-representation-changes-in-post-training` would be the first.
- **Frame against requires:** a view's definition swap applies to `requires` only, so swapping to a looser sense
  when the frame already holds the stricter one changes nothing, without saying so. Guidance ("frame wide, require
  narrow") and a view gap report (claims that meet the substituted definition and the frame's other conditions but
  are not linked); perhaps a rethink of the two to make them more intuitive.
- **The bare construct frames** (`question_warnings`), as under "Build".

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
- **Not linked though the frames match:** Betley c19, c22 (needs `unit_reporter`), c28, c29 (reversal training is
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
- **Blind checks:** Binder et al. has had one blind coding by another family; Ji-An Li et al. (PR #16), Lu et al.
  and the other step-1 records wait for one.

## Build

- **Construct frames:** nine questions frame on the bare `introspection` label, which has two definitions
  (`question_warnings`); frame each on the definition meant, or say why the label is enough.
- **Model scope:** the conflicts view does not show which models each side is scoped to, so two claims in one
  study that differ only by model show no difference. *(log)*
- **Candidate lists** are long where a frame is one broad value. Frames need tightening, or a rule that a frame
  listing several values of one facet means all of them. *(log)*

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
