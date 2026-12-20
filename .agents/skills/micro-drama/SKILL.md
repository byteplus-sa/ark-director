---
name: micro-drama
description: Orchestrate short-form episodic drama from a supplied premise or serial format through canon, shots, review and delivery. Preserve the brief's language, aspect, ending and season conventions. Use for one episode or a batch, including vertical micro-drama. For an isolated prompt use its authoring skill.
---

# Micro-Drama

Produce one or more micro-drama episodes in the requested format. Derive the
runtime, number of scenes and shape of the ending from the premise and delivery
constraints. This skill owns
the episode format and its production sequencing. Market story craft, such as
tropes, dialogue register and cultural signifiers, belongs to a market writer
skill. Stage, approval, Studio, prompt-review and submission rules come from
`AGENTS.md` and the production contracts; this skill does not restate or relax
them.

## Inputs and outputs

Input: a market or audience, a premise or formula, the episode count, and any
locked dialogue, cast or approval mode. Use a market writer for requested cultural or language support. A locale selection
does not select an episode formula. Preserve a supplied script or settled season
pattern. Use [episode structure](references/episode-structure.md) when the caller
selects the serial format.

Output per episode: a project under `projects/<slug>/` with all eight production
stages closed, a final master in the selected format, subtitle sidecars in the
requested languages, locks, and an honest defect list. For requested subtitles, confirm their language; never assume English.
For a batch, also a portfolio page
and an optional full-episode showreel.

## Workflow

1. **Brief.** Record the premise, relevant cast and places, threshold props
   and exact dialogue where present. Choose the aspect ratio, duration and sound
   from the brief. Preserve requested grade, purposeful silence and source locks.
   Run `brief-intake` for material gaps and initialize Studio at the selected
   delivery target under the [production policy](../../contracts/production-policy.md).
   Resolve the compact premise: intended audience response, what carries
   attention and why the ending matters. Alternatives are only for unresolved
   or requested direction. Record early sound and editorial intent, including
   silence, and project-specific artistic criteria for actual take and
   final-edit playback/listening; no final audio assets are needed at intake.
2. **Breakdown.** For new or revised character performances, run
   `acting-direction` before shot design and record `## Performance plan`
   under the [performance contract](../../contracts/performance-direction.md).
   Use `scene-craft` for the selected framework without forcing its
   five-element engine. Coordinate `seedance-fight-choreography` for fights.
   Hook/Turn/Cliffhanger at about 15/20/15 s is an optional episode template.
   Preserve supplied structure, including scenes without a turn. Derive clip
   groupings and shot durations from perception and generation feasibility;
   equal timing, repeated framing and sustained holds need no contrasting shot.
   Write the ordinary event directly. Select shot design for requested coverage, difficult staging or an observed problem. Choose actor energy, camera energy and edit
   rhythm separately. Kinetic dialogue is valid when required delivery and
   performance retain readability at the planned framing and speed.
   Walk every beat against the element-identification
   contract.
3. **Canon.** Character sheets, location plates and threshold props as one
   Seedream image each by default, three-sample sets in strict mode, or the
   user's requested count. Keep the cast distinct and faithful to the supplied people and setting. Inspect every image and
   select with hash-bound decisions.
4. **Storyboard.** Optional planning and review grid per scene. It is never
   bound as a Seedance reference; its staging goes into the prompt text. Skip
   the stage when the shot plan already carries the staging.
5. **Audio preparation.** Mark it skipped unless the user requests a separate
   lip-sync track. Preserve the selected sound route, including a wordless episode or an exact supplied master.
6. **Shots.** Encode performance beats with `seedance-acting-console`.
   Require applicable `acting.plan_bound` and `fight.readable_exchange` checks.
   Inspect actual registration, listening, response and delivery before
   selecting or promoting takes; transcript accuracy alone is insufficient.
   Preserve deliberate stillness and exact dialogue without motion quotas.
   Write each clip prompt from its shot intent with `seedance-prompt`, binding
   element references only. For requested Filipino speech, compose with
   `seedance-prompt-25-filipino`. Apply the
   prompt, dialogue-timing and QA rules in the
   [production recipe](references/production-recipe.md). Default review uses
   inline preflight; strict uses detailed `prompt-review`. Applicable acting
   and fight checks require matching evidence in both modes. Register the
   operations, submit independent planned clips in parallel within scope and
   inspect each take. Exact standard 2.5 and Premium require a 480p native Draft
   first. Other routes follow their verified profile. Promote only selected
   eligible native tasks. Ordinary previews need fresh finals. Repeat final QA.
7. **Assembly.** In Studio, follow the approved structure. An explicitly selected serial template can place a cold open, title and to-be-continued card. Cuts,
   holds and transitions follow editorial intent, with the approved look. Preserve native audio unchanged; report dialogue
   defects and obtain explicit audio-edit or retake scope. Add a
   subtitle sidecar for each requested language. Picture and audio locks come from
   real playback and listening evidence. Verify that trims retain accepted
   performance beats and any fight exchange continuity. Review the project's
   artistic criteria with artifact hashes and timestamps; final sound cues
   follow the measured cut and actual listening. Missing inspection or a failed
   critical criterion blocks acceptance in either approval mode.
8. **Delivery.** Final lock and passing Studio stage-exit checks, with the final
   master from `studio_project.py render`; FFmpeg assembly, subtitle and
   explicitly requested audio work is placed in Studio as a clip or overlay and rendered, not
   delivered directly (pre-Studio canvas: `--check --stage delivery`).

For a batch of episodes, follow [batch production](references/batch-production.md):
one agent per episode with exclusive project ownership, on-disk checkpoints,
and a single integrating manager.

## Non-negotiables

- Generated footage stays text-free. Titles, cards and subtitles are added in
  post from deterministic sources; no AI or fictional label is added unless
  required.
- Storyboards are never Seedance references. Bind character, location and prop
  elements; write staging in the prompt.
- When the optional hook template is selected, place its hook in the first
  3 s; a title card must not consume that window. Preserve a supplied held
  opening or different ending instead of imposing this arc.
- Every spoken line is checked word by word against the locked dialogue with
  speech-to-text before a take can pass. A model's own summary of what was
  said is not sufficient.
- Retakes fix hard-gate failures only, as a new
  take at the required stage. Dialogue errors require a scoped repair or retake decision.
  Record residual defects instead of silently promoting a flawed take.
- Provider success is `review`, never approval. Never resubmit an ambiguous
  paid operation; reconcile it from the task registry.

## References

| Need | Reference |
| --- | --- |
| Beat timing, hooks, reveals, cliffhangers, cards, brief fields | [Episode structure](references/episode-structure.md) |
| Canon appeal, prompt clauses, dialogue timing, draft-promote, QA gates, scoped repairs, assembly | [Production recipe](references/production-recipe.md) |
| Several episodes in parallel, checkpoints, portfolio, showreel | [Batch production](references/batch-production.md) |

Workspace contracts: [production policy](../../contracts/production-policy.md),
[element identification](../../contracts/element-identification.md),
[audio-video alignment](../../contracts/audio-video-alignment.md).
