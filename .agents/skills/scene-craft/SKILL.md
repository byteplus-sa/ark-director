---
name: scene-craft
description: Write and audit screenplay scenes using an explicitly selected craft framework. Use for scene drafts or structural feedback; the bespoke five-element engine is an option, not a universal defect gate.
---

# Scene Craft

For generic Seedance creative text, the caller may compose with `seedance-prompt`.
Preserve the selected model, medium, exact dialogue and supplied framework;
the caller owns verified exact-model settings, review applicability and execution.

A skill for writing and auditing scenes/sequences with an explicit framework.
The five-element method below is also present in the user-supplied Higgsfield
prompt-engine skill. Retain it here as one selected framework instead of
creating a duplicate prompt-engine entrypoint. Scene craft is not the
Seedance prompt grammar, and this leaf does not invoke sibling skills or
submit media tasks.

## Framework selection

Name the **selected framework** before writing or auditing. Use the framework
confirmed in the request or brief. If none is selected, ask which criteria to
use, offering this five-element engine as an option rather than silently making
it the standard for every story. A supplied script and its approved intentions,
including observational, episodic, non-causal or wordless forms, remain authoritative.

The five definitions, chain checks and failure labels apply **only when
this engine is selected**. Preserve their bespoke meanings in that mode; do not
substitute textbook definitions. With another selected framework, use its stated
criteria and retain the evidence, uncertainty and lock-preservation rules here.
Missing engine elements are not universal defects or production approval gates.
Changing locked pages requires a separate authorized revision.

---

## The Five-Element Engine

Only when this engine is selected, read its [definitions and causal chain](references/five-element-engine.md)
before writing or auditing. Preserve the specific meanings of Goal, Obstacle,
Tactic, Reversal and Value Shift. For another framework, skip these definitions
and use the selected criteria.

## Mode selection

Decide which mode the request calls for. If unclear, ask one short question.

- **AUDIT** — the user gives an existing scene/sequence/outline/script (pasted, or a file to read) and wants it tested/diagnosed.
- **WRITE** — the user asks you to write a scene, draft an option, or co-write. ("Give me an option for…", "write the scene where…")
- **CO-WRITE** — back-and-forth: the user writes, you respond with options/fixes, repeat. Run AUDIT logic continuously as you go, and deliver any new pages in screenplay format.

---

## Input handling

- Pasted prose / beat outline / scene → work directly.
- `.docx` / `.pdf` / Fountain / Final Draft / "read the whole thing" → read the file first (using your available file-reading tools), then audit/write.
- If given a full script and asked about structure, first **segment it into sequences** (jeopardy-opens → jeopardy-resolves) before auditing, and audit sequence by sequence.

---

## Evidence-grounded audit contract

When the engine is selected, preserve the five bespoke definitions in the engine guide exactly.
Apply the selected criteria to evidence, not an invented version of the screenplay. For every claimed causal link,
identify a line, beat, stage direction, or supplied context that supports it.

| Evidence state | Meaning | How to report |
| --- | --- | --- |
| **Established** | Explicitly shown or stated in the supplied material | Cite the beat/line and describe only what it supports |
| **Inferred** | Plausible reading supported by clues but not explicit | Name the clues and inference; allow a competing reading |
| **Missing** | Necessary context is absent from the supplied material | State the gap; do not invent a motive, geography, history, or failed beat |

Audience before/after verdicts are interpretations: connect each to established
behavior and label the verdict itself as inferred. A declared author intention
may establish the intended effect but does not prove the current pages achieve it.
Separate the character's knowledge at each tactic from facts revealed later.

Build a compact beat ledger when the causal chain is unclear:

| Beat/line | Observed action or new information | Character knowledge at that moment | Engine link | Evidence state |
| --- | --- | --- | --- | --- |
| <locator> | <what is on the page> | <known / inferred / missing> | <goal, obstacle, tactic, reversal, or value shift> | <established / inferred / missing> |

For geography, establish who is where, what blocks the path, what can be seen
or reached, and which movement changes that. Unclear staging is an evidence
gap, not permission to add an exit, helper, prop, or power. Distinguish a weak
causal link from a merely unstated orientation cue.

Assess only the supplied scope. An excerpt that ends before a jeopardy resolves
cannot fail the resolved-sequence reversal test on that basis. An unknown story
goal limits the goal-link judgment; review the local obstacle/tactic evidence
while requesting the missing context. Do not turn missing evidence into a fail.

Before suggesting a repair, state the locked facts, the exact weak or missing
link, and the smallest beat change that could repair it. Explain the causal
consequence: what information becomes available, what tactic it now motivates,
and what downstream beats remain intact. Proposed new facts are **hypothetical**
until accepted; do not backfill them as existing evidence in the audit.

Read [Hypothetical causal repairs](references/causal-repairs.md) only for unclear
geography, unsupported motives, or unnatural dialogue. These examples demonstrate
minimal repair and uncertainty handling without replacing the five definitions.

## AUDIT mode — procedure

For the selected engine, work the chain in order. For another framework,
substitute its confirmed criteria without requiring engine labels. For the
scene (and, for reversal/value-shift, the enclosing sequence):

1. **Goal** — State the scene goal and its supporting beat. Is it a causal link toward the established story goal? Apply the removal test only to the supplied causal context. If the story goal is missing, mark that judgment incomplete and ask for it while reviewing the local chain.
2. **Obstacle** — Name the strong circumstance and **exactly what it jeopardizes** and at **what scale** (stage / whole goal). If nothing is genuinely at risk → flag slack.
3. **Tactic** — Identify the tactic(s). Is each a reasonable guess on the hero's current knowledge? Is it **forced by** the jeopardy? Does each outcome **return information** that reshapes the next move? Flag wheel-spins (zero-information failures) and unmotivated tactics.
4. **Reversal** — Locate the reversal(s) and supporting beats. Which form (action-flips / hidden-agency / general)? Confirm **≥1 per resolved sequence**. A fully supplied resolved sequence with zero fails; an incomplete excerpt receives an explicit unresolved judgment.
5. **Value Shift** — For EACH reversal, name the audience's **before-verdict → after-verdict** on the character. If you can't → the reversal is **inert** (flag it as the priority fix). Then assess the **trajectory** across the sequence: deepening designed arc, or random flip-flop?

### Audit output (in chat — NOT a file)

Use this structure:

```
SCENE/SEQUENCE: <one-line identification and supplied scope>
SELECTED FRAMEWORK: <confirmed framework and criteria; adapt CHAIN CHECK for other frameworks>
LOCKS: <established facts and user constraints>
EVIDENCE: <beat/line citations with established / inferred / missing status>

CHAIN CHECK
• Goal — <verdict + one line>
• Obstacle — <what's jeopardized + scale + verdict>
• Tactic — <forced? reasonable guess? returns info? verdict>
• Reversal — <form + present? ≥1 in sequence? verdict>
• Value Shift — <before-verdict → after-verdict per reversal; or "INERT"; trajectory note>

WEAKEST POINT: <supported weakness under the selected criteria, missing evidence, or none>
UNCERTAINTY: <what cannot be judged from the supplied material>

WHAT IF…
1. (Minimal fix — preserve the user's version) <a HYPOTHETICAL bounded repair, its causal consequence, and preserved downstream beats>
2. (Clean fix — fully works) <a version that fully works even if it departs more from the original>
3. (Optional — only if it genuinely adds something) <…>
```

The three-tier "What if" rule (this skill's spec — follow exactly):
- **#1 Minimal:** start from the user's own version; change only the single weakest point so the rest of their scene still works.
- **#2 Clean:** your version that fully works, even if it departs more from the original.
- **#3 Optional:** include a third only if you feel it's genuinely necessary / adds something.

Any rewritten lines or beats in a "What if" must be delivered in **Final Draft screenplay format** (see Output formatting) so the user can paste them straight into FD.

---

## WRITE / CO-WRITE mode — procedure

Before writing, distinguish supplied facts from proposed beats. For the selected
engine, name all five for the planned scene/sequence; missing foundations remain questions or explicit
hypothetical choices rather than invented user-approved canon:
- the scene **Goal** as a causal link toward the story goal,
- the **Obstacle** and exactly what it jeopardizes (+ scale),
- the **Tactic(s)** as forced, reasonable guesses that return information,
- at least one **Reversal** in the sequence (name its form),
- the **Value Shift** each reversal produces in the audience (before-verdict → after-verdict).

If the selected framework needs a story goal or genre/theme that is missing,
ask briefly. Do not assume psychological drama or thriller, or invent a goal
for a form that does not require one.

Write in **Final Draft screenplay format.** After delivering pages, optionally give a one-line note on which reversal lands and what value shift it creates, so the user can see the engine working.

When asked for an **option**, give a clean self-contained scene in FD format. When asked for multiple options, make them differ in **tactic and/or reversal** (so the value shifts differ), not just tone.

---

## Output formatting (Final Draft / screenplay)

Deliver scenes and rewritten beats in standard screenplay format so they paste cleanly into Final Draft:

- **Sluglines** in caps: `INT./EXT. LOCATION - TIME`
- **Action** in present tense, left-aligned prose.
- **Character cue** in caps, centered convention (just caps on its own line in chat).
- **Dialogue** under the cue.
- **Parentheticals** in `(lower case)` on their own line under the cue when needed.
- Keep it clean — no scene numbers unless the user is working in a numbered draft.

Example:
```
INT. PITCH ROOM - DAY

MARCUS straightens his collar. Fresh shirt, still creased
from the bag. He smells like hotel soap and panic.

MARCUS
Thanks for seeing me on short notice.

The BUYER doesn't look up from the file.

BUYER
(turning a page)
Short notice is the only kind you give.
```

---

## From scene to video (composition hints)

When an approved scene goes to Seedance, translate its beats into coverage; these are
prose hints for the calling workflow, not steps this skill runs:

- **Coverage follows the approved scene.** A held shot can carry several beats;
  one beat can span several shots. Preserve approved timing, quiet holds,
  wordless passages and framing. Make action and intent readable without
  imposing one beat per shot, a fixed shots-per-generation cadence, or a
  mandatory reaction close-up. Split generation at verified model limits
  without turning every technical boundary into an editorial cut.
- **Performance handoff.** Pass source beat/line locators, character knowledge,
  intentions, locked words and end state to the caller for `acting-direction`.
  It derives performance tactics, triggers and listening; shot design tests
  readability, and `seedance-acting-console` encodes the result. An audience
  value shift is not an emotion the character must perform.
- **Dialogue budget.** Derive timing from the actual words, speaker, pauses
  and delivery; verify with playback and listening. Keep room for the final
  word and intended tail rather than using a universal speech rate.
- **Continuation capability.** The caller checks whether the selected operation
  supports editing or extending the supplied clip. This craft
  skill does not establish a provider restriction. When a new generation is
  required, carry the prior end state as text geometry through `blocking-map`
  and approved elements, placing cuts according to approved coverage.

## Reminders

- The five definitions above are this skill's own, not the textbook's. Re-read before judging.
- The engine is genre-agnostic. Confirm genre, theme and idea with the user when writing.
- Audit is in-chat prose; rewrites within it are in FD format.
- Under the selected engine, prioritize **a reversal that turns the plot but does not move the audience's verdict**. Do not apply that failure label to another framework.
- When an audited scene becomes a storyboard or video, the caller may compose with `blocking-map` for staging and `seedance-prompt` for creative text. Verify settings for the selected exact model separately.
