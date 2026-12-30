---
name: brief-intake
description: Interview for gaps in a creative brief, then outline scenes and their directing rules. Use for brief development, directing bibles, and scoped revisions. Never generates media.
---

# Brief Intake

Translate intent into a usable creative direction. Genre is context, not a
lookup key that selects a look. Preserve the user's existing creative choices
and authorization; distinguish recommendations from confirmed decisions.

## When to use

Use during project development, when a brief needs sharpening, or when the user
requests recommended directing choices. This leaf capability writes a brief or
proposal; it does not invoke other skills or generate media.

## 1. Read intent and constraints

Read the supplied brief and existing confirmed decisions first. Extract:

| Input | Question it answers |
| --- | --- |
| Audience and context | Who sees it, and where or under what viewing conditions? |
| Intended reaction | What should the viewer feel, understand, remember, or do? |
| Central visual idea | What specific event, contrast, image, or recurring action carries that reaction? |
| Story/product truth | Which supplied facts, characters, relationships, and claims must remain accurate? |
| Constraints | Runtime, format, available references, delivery needs, forbidden changes |
| Tone/genre references | What useful quality is being borrowed, and which convention should be avoided? |
| Confirmed decisions | Which axes and identities are already accepted? |
| Where the feeling lives | Which channels carry the intended feeling: performance, sound, light, framing, edit, literal effects or a combination? |
| Source bible | Is there a source text, script, brand book or prior canon whose lines and details must survive every stage? |
| Quality bar | Whose reaction is the bar: a named person, the user's own taste, or a past version of the user? |
| Sound plan | Does anyone speak on camera, or is the sound ambience, score or silence? |
| Look | Is this preservation/conform, a requested look, or delegated art direction that can propose a custom palette, lens or capture-format look? |
| On-screen copy | Which titles, captions, CTA, logo or end card does the piece carry, and is any label required? |

When a tone or genre reference is a **concrete brand video ad or other footage**
(URL, campaign name, or user-supplied file) meant for visual or motion
inspiration, record it under constraints or creative intent and **hand off** —
this skill does not download or analyze media. Downstream work must obtain
decodable local media for native host-agent video/image inspection. Inspiration
stays inspection-only; route authorized adaptations to `template-factory` for
direct reference by default or an explicitly requested storyboard, with local timing
measurements and timestamped evidence. Do not require an analysis upload or
cloud LLM call when native inspection suffices. Available MCP understanding,
ASR and separation tools may fill capability gaps under privacy and cost
constraints; local-only tools are not required. Audio needs verified
audio perception or human listening. Transcripts, scripts and article write-ups may note claims or dialogue
but must not replace watching the video.

### Interview before choosing the story

Read the supplied material and previous answers. Separate what the user has
settled, what they have asked you to invent, and what is still theirs to decide.
If two plausible answers would produce different scenes, stakes, proof or endings,
**ask before drafting**. A subject and a mood are not permission to invent a
personal memory, choose a protagonist, or decide what the ending means.

Briefly reflect what is known, then ask the one to three questions whose answers
would most change this brief. Ask in the user's terms: "Whose last evening is
this, and what do you want us to understand about it?" is more useful than
"What tone?" Offer concrete alternatives or "you decide" when helpful. Use
one question at a time when requested. **End the turn and wait**; do not append
a speculative treatment, scene breakdown or prompt. On reply, use the answer
and ask only about any remaining consequential gap. If the user says
"interview me first," honor that even when you could draft now: invite them
to settle or refine a meaningful choice. `approve_for_me` does not answer it.

Otherwise, when the answers are already in the brief, proceed without a ritual check-in.
Honor "you decide" within the delegated scope. If questions are ruled out but
facts are missing, leave those facts open rather than fictionalizing them.
When a missing detail would not change the story, leave it unspecified: an
account that says "we" does not establish which two people to put in frame.
Minor reversible craft choices can be suggestions; absent genre is not a blocker.

For delegated creative authorship, invent in-scope fictional staging, actions,
imagery, performance intentions and visual metaphors that serve the brief.
Label additions as creative proposals, not established source facts or user
approvals. Preserve factual claims, supplied scripts, identities, source edits
and explicit locks. A source-preserving task changes only its authorized
`may_change` scope; creative delegation does not reopen protected material.
Missing source facts remain unresolved. For a grounded one-line idea, or a
request to invent the story, draft in the same reply; label your choices as
proposals. Do not make the user choose a lens to get a story outline.

Three questions sharpen a dramatic brief without adding a questionnaire.
Answer them from the brief when you can and ask only when the answer changes
the result:

- **Where does the feeling live?** Suggestion, spectacle, absurdity, intimacy
  and counterpoint are equal tools. Choose their scale and frequency from
  intent, without a ceiling on stylized imagery or a minimum spectacle quota.
  Preserve quiet observation when requested; maximalism need not be reduced
  to a single symbolic image. Fast, loud or saturated is not inherently better.
- **Is there a counterpoint?** A location, prop or sound that plays against
  the genre can suggest a fictional world's rules without dialogue (an exam
  held in a barn may suggest improvised care, not prove there are no clinics). Propose one only
  when it serves the reaction.
- **What is the bible?** When a source exists, list the lines, images and
  details that must survive, and recheck them at script, generation, edit and
  music. Fidelity to the source is a confirmed decision, not a style.

State the creative spine in one sentence: **For [audience/context], show
[specific idea] so the viewer [intended reaction].** This is an aid to reasoning,
not mandatory output syntax. A static asset can use a visual contrast rather
than a narrative event; a sound-only brief can use a sonic idea.
For new or materially revised moving-image work, complete the compact premise:
intended audience response, what carries attention, and why the ending matters.
An ending may sustain a question or observation; no reversal or stylistic arc
is mandatory. Use supplied answers, and resolve only material gaps.

### Full multi-scene brief

Once material choices are settled or delegated, return three compact sections
for a full multi-scene brief. Respect a narrower request or supplied format.

- **Creative Bible** — State the premise, audience response and visual and
  sound direction. Include relevant characters, world and continuity anchors.
- **Scene Breakdown** — Follow the audience through the scenes in order.
  Connect each action or hold to its purpose, the state it leaves and a
  visible or audible check.
- **Project Rules** — Separate confirmed locks and prohibitions from proposed
  choices. Identify allowed variation, local exceptions and the source or
  approval behind each constraint. Keep unresolved decisions explicit.

For authorized project creation, save all three sections in `project.md`
prose alongside the existing decision metadata. On revision, update only
the affected material. Chat-only briefs stay inline.
If a requested save has no clear, writable destination, return the prose
inline and explain what is missing. Only report a save after verifying it.

### Break down the scenes in the brief

When developing a sequence, include the **ordered scene breakdown** in the
reply that delivers the brief, even if the user supplied a paragraph and no
scene names. Do not merely offer to break it down later. With a script, retain
its IDs, order, wording and reveals; cite the relevant passage. With an
original premise, propose and number the natural divisions. Mark invented
events and boundaries as proposals, not approved canon.

Give each scene a short name, its purpose, who or what we follow, what the
viewer sees or hears, and the state it leaves for the next scene or ending.
A sustained state is valid. Place the applicable directing rule and its
observable check alongside the action rather than repeating the sequence in
a second table. Use duration estimates only when a runtime warrants them.
One continuous scene can have beats without invented cuts; a single still,
prompt edit, or rules-only request does not need a breakdown. This is an
inline creative outline, not a shot list or a set of production manifests.
See the [interview and resulting breakdown](references/worked-repairs.md#from-a-gap-to-a-scene-breakdown).

### When scenes or assets share a direction

For linked deliverables that need a common direction, or an explicit directing
bible request, include the smallest useful bible once material gaps are
answered or delegated. Name the theme as something the audience should
recognize. Turn it into a few visible or
audible rules: what stays true, what may change, and where an exception applies.
Show how a rule reads in each relevant named scene or asset and what a reviewer
would look or listen for. Use existing beat IDs when useful; the script or scene
list still owns events and their order. See the [two-scene example](references/worked-repairs.md#one-rule-two-scenes).

Distinguish supplied evidence (cite the script line, bible section or brand
rule) from a new `proposed` choice. Flag conflicting sources instead of inventing
canon. Return the bible inline, or use prose in `project.md` when project edits
are in scope; no new manifest or approval round is needed. Unless a bible was
requested, apply the relevant rule directly for one prompt or a narrow change
and revisit only its dependents.

## 2. Settle the production-critical defaults early

These choices change how footage is generated, so record them in the first
proposal for any moving-image brief instead of discovering them at assembly.
Each is a proposal with a reason until confirmed. When the brief already
settles one (a "silent" spot is `silent`), record it in one line without a
question; static images and sound-only briefs skip the ones that do not apply.

- **Audio route.** Choose by sound ownership, not the presence of speech.
  `native` serves on-camera dialogue and requested diegetic sound, including
  wordless scenes; `picture_only` serves an exact master or controlled post
  sound, with silent picture and the authorized bed added in post; `silent`
  preserves purposeful silence. Separate lip-sync audio remains opt-in:
  use `lipsync_audio` only for a requested separate dialogue track. Preserve
  accepted routes. A draft may propose sound or leave its route open. If audio
  ownership is unresolved and affects the requested result, ask before generation.
  Wordless scenes may use native sound. Confirm supported controls;
  native audio may add unwanted speech or music despite exclusions. A post
  bed needs cue alignment to the measured cut, not a promise of frame sync.
- **Look.** For delegated art direction, propose a custom palette, lens
  character or capture-format look when it serves the idea; no preset name
  is required. A neutral or ungraded look is equally valid. For technical
  conform or source-preserving work, retain original colours and optics
  without added grade, grain, halation or vignette unless that axis is
  authorized to change. Preserve approved palettes and explicit ungraded
  delivery. Record the proposed route: video texture/format treatments belong
  in post; a generation-time colour or lens proposal must say what it changes.
- **Coverage intent.** For ads and TVCs as for other moving images, derive
  duration and coverage from what must be perceived. Short multi-shot sequences,
  equal durations, repeated framing, sustained holds, contrast and a `wow`
  image are choices, not quotas. Separate generation feasibility from cadence.
- **Sound and editorial intent.** Name a few picture-and-sound relationships:
  what reveals, withholds or emphasizes the idea, including purposeful silence.
  Plan this before generation without requiring final audio assets early.
  Final cues follow the measured edit and actual listening.
- **Acceptance.** Record a small set of project-specific artistic criteria,
  identifying critical evidence for takes and the final edit. Require
  timestamped actual playback/listening before selection, promotion and final
  acceptance; technical success or a transcript alone cannot establish impact.

Also list the on-screen copy as post overlays: generated footage stays
text-free, and no "AI-generated" or "fictional" label is added unless the user,
platform or brief requires it.

## 3. Choose the appropriate depth

- **Fast proposal (when ready):** give one compact treatment tied to the creative
  spine and the axes needed to execute it. Start with the
  visible or audible event, existing locks, and how the viewer will recognize it.
  Choose camera, lighting, pace and look when they support that event. Record sound
  ownership when it affects generation. Do not generate alternatives simply because a project is new.
- **Exploration:** only when direction is unresolved or the user requests
  alternatives, offer materially different treatments or a focused question.
  Two treatments are a useful option, not a required exploration exercise. Distinguish
  them by central idea, viewpoint, or emotional strategy, not a lens or palette
  swap. Each names its idea, key visible/sonic moment, rationale, and tradeoff.
  Do not generate either or treat a recommendation as selection.
- **Full Q&A (opt-in):** walk applicable axes with rationale and alternatives
  when the user requests it. Do not revisit already accepted choices unless
  their prerequisites changed or the user wants a revision.

For example, an invitation to feel welcome might use a subjective doorway view
with people making room, or a still overhead table accumulating personal objects.
The alternatives change the storytelling mechanism; warmer versus cooler grading
of the same shot does not constitute two treatments.

## 4. Derive applicable axes from the idea

Every recommended choice needs a concrete visible or audible purpose and a
tradeoff where it affects feasibility. Choose coherent instructions over an
exhaustive preset stack. A clear event can stand on its own. Record a named
control or a creative proposal where it changes what the audience perceives.

| Axis | Derivation | Composition hint for a calling agent |
| --- | --- | --- |
| Structure | Narrative development needs an event and progression; one-off static assets do not | `scene-craft` |
| Acting | Derive source-bound intentions and listener tasks only if a performer matters; preserve stillness and match evidence to framing | `acting-direction` for planning; `seedance-acting-console` for encoding |
| Camera | Choose viewpoint, framing, movement or stillness that reveals the central idea; repetition is valid | `seedance-shot-design`, then `seedance-camera-presets` |
| Lens | In delegated art direction, propose custom perspective, separation and optical character; preserve source optics and lens locks in scoped edits | `seedance-lens-presets` |
| Lighting | Motivate a source and its direction; stable light or change follows intent | `seedance-shot-design`, then `seedance-lighting-presets` |
| Grade | Propose a custom look within delegated art direction; preserve approved palettes and ungraded conform/source edits; disclose prompt versus post route | `color-grade-palettes` |
| Pacing | Give the action enough time; stillness, repetition, contrast, and escalation are choices | `seedance-pacing-presets` |
| Staging | Define geography only when action or relationships depend on it | `blocking-map` |
| Medium | Preserve requested medium; propose only when the idea benefits from that choice | `seedance-animation-styles` |
| Audio | Record the audio route (native, picture only, lip-sync audio, silent); separate lip-sync audio remains opt-in | `seed-audio-prompt` / `seed-audio-commercial` |

These hints do not require loading sibling skills. Never require acting for a
product-only still, a camera move for an audio brief, or a speed ramp because a
genre is energetic. Keep unspecified axes available for the agent to decide. Genre examples such as noir concealment or comic reaction
holds are optional creative heuristics, not model requirements or performance
claims. A bright noir comedy can use information withholding in cheerful light;
it need not inherit a neon palette or fear performance.

For hybrid briefs, combine compatible intent, not the first matching genre row.
When signals truly conflict, preserve explicit choices and identify the smallest
remaining decision. Explain what each interpretation would make the viewer feel.

## 5. Confirm and persist the right scope

For new projects, record `review_mode: default` independently of
`approval_mode: approve_for_me`. Review mode is `default` or `strict`; absent
means default for new actions, invalid values block production. Default means
minimal inline preflight and actual output sanity, not a full prompt-review
checklist or mandatory report. Plan one image unless a count is requested and
native 480p Draft-first regular Seedance 2.5 video in both review modes.
Strict retains the detailed workflow. Neither review mode grants approval or
changes existing user locks or requested scope.

Present the proposed direction with reasons, then identify decisions actually
requiring acceptance: a new concept, a changed lock, or an impactful assumption.
For project work, read `approval_mode` from `project.md`. In `approve_for_me`,
the agent may confirm disclosed creative defaults against the brief and record
their rationale; in `ask_for_approval`, leave them proposed until the user
accepts the displayed set. Do not demand a fixed checklist of confirmations
for prompt-only drafts. Silence and an undisplayed default do not approve a
set. An explicit acceptance of a displayed set confirms that set. Existing task
instructions can already establish an accepted choice; do not request it again.

When project-file updates are in scope, record in `project.md`:

```yaml
review_mode: default
approval_mode: approve_for_me
creative_intent:
  audience: first-time visitors
  reaction: feel welcome
  central_idea: a crowded table makes room for one more place setting
  feeling_lives_in: the space the family makes, not anyone's words
  quality_bar: the user's memory of their grandmother's table
  on_screen_copy: end card with the dinner date, added in post
  source: user_confirmed
directorial_axes:
  energy:
    value: restrained
    rationale: a quiet welcome reads as warmth, not spectacle
    source: proposed
  camera:
    value: overhead start, slow lateral drift as each setting arrives, low-angle hold on the extra place
    rationale: the change in shared space carries the welcome, and the final hold lands it
    source: proposed
  lighting:
    value: warm overhead lamp as the one source; the extra place catches the light last
    rationale: the light moves attention to the new place
    source: proposed
  grade:
    value: ungraded, original model colours
    rationale: the warm lamp already carries this quiet treatment; a post look adds nothing here
    source: defaulted
  audio_mode:
    value: picture_only
    rationale: an ambience-and-score piece; native audio can add speech or music, so the bed is built in post
    source: user_confirmed
    approval_evidence: "User accepted silent picture with a post ambience bed."
locked:
  audio_mode: picture_only
```

`proposed` means recommendation; `defaulted` means a disclosed working assumption;
`agent_confirmed` is a mode-authorized brief decision, and `user_confirmed`
records an explicit user choice. Only confirmed choices enter `locked`, and an
agent cannot replace a `user_confirmed` lock. Preserve prior evidence for unchanged
choices. Scene overrides carry their own value/source/evidence and do not overwrite
project-wide locks. For a one-axis revision, change that axis and identify any
actual downstream dependency; do not reopen the whole brief. In prompt-only or
chat-only work, return the proposal without creating project files.

## Worked repairs and checks

Read [worked repairs](references/worked-repairs.md) when a proposal feels generic,
a hybrid brief produces competing defaults, alternatives differ only in style,
or an ad brief leaves its sound and shot structure to the edit.
These are hypothetical teaching cases, not measured generation outcomes.

On a discovery turn, return the questions and wait. When delivering a sequence
brief, include its scene breakdown. Check that the proposal serves the stated reaction, names a
specific idea, says where the feeling lives, respects constraints, accepted
choices and any source bible, records the audio route and look for moving
images, and omits irrelevant axes. The compact premise, early sound/editorial
intent and project-specific criteria are complete for new moving-image work.
Alternatives appear only when direction is unresolved or requested and differ
in mechanism. Unknowns remain labeled; recommendations remain unapproved until a
mode-authorized decision is recorded. Evaluate the reasoning and usefulness,
not exact headings.
