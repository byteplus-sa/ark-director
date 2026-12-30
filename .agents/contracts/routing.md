# Tool and skill routing

Generic Seedance creative text may use `seedance-prompt`; retained versioned
adapters remain available for verified selected bindings. Review applicability
is resolved by exact model and operation before genre or language.
See [Seedance execution profiles](seedance-execution-profiles.md) for opt-in
version-2 evidence, independently bound provider/revision expectations,
persisted capability digests and pre-write/pre-submission validation. Exact
legacy Standard/Premium native 480p Draft policy remains unchanged; new
Seedance bindings need a verified operation profile, not name-substring dispatch.
Unknown support blocks execution, not prompt-only writing.

| Intent | Route |
| --- | --- |
| Platform administration, catalog, pricing, billing, interactive generation | Available Ark CLI skills and current CLI help |
| In-agent durable generation | Connected Seed MCP tools, including hosted or legacy bindings; persist project-local media and request/task evidence |
| MCP unavailable before submission | Equivalent Ark CLI transport if it supports the same required contract and authorized operation |
| User explicitly requests direct HTTP/curl generation | Use the documented endpoint and exact API contract; resolve credentials from runtime configuration, record `curl` as the transport, and preserve the same review, registry, persistence and reconciliation gates |
| Timeout after possible submission | Reconcile the existing operation; changing transport is not permission to submit twice |
| Brief interview, directing bible or creative sequence breakdown | `brief-intake` for the writing. Keep production setup and shot planning separate. |
| Prompt composition only | Relevant independent prompt skill; no asset-generation or production-lock ceremony for a writing-only task |
| Video character turnarounds, animated identity references or performance cards | `seedance-character-sheet`; prompt-only from selected designs, with caller-owned generation, review and asset registration |
| Single-character source-video swap | `seed-genjutsu` with default-on [Seedream 5.5 scene preparation](../skills/seed-genjutsu/references/scene-image.md); explicit off wins. Prompt-only returns two blocks/pending scene; production prechecks both combinations, selects the still and rebinds video within authorization |
| Restyle or motion transfer from source video | `seed-genjutsu` with default-on [visual preparation](../skills/seed-genjutsu/references/visual-reference.md): frame plus optional supplied refs to Seedream, then original video plus supplied refs and selected still to Seedance. Explicit off wins; both complete combinations are checked before dependent assets |
| Multi-scene production | `film-production`; declared orchestrators route specialist work |
| Scene writing or structural feedback | `scene-craft`; preserve supplied writing and explicitly select the craft framework |
| Character intentions, listening and performance beats | `acting-direction`; source-bound performance plan before shot design |
| Seedance performance cue encoding | `seedance-acting-console`; consume the supplied plan without repeating scene analysis |
| Staged fight choreography | `seedance-fight-choreography`; optional screen-action planning with stable actors, props and readable exchanges |
| Exact static copy, poster, UI, title/end card, product grid, logo/price/CTA layout, or transparent overlay | `html-graphic-render`; keep source and inputs local, render exact-size PNG, and preserve provenance |
| Invented photographic or illustrative still | Appropriate Seedream skill; hybrid work finishes exact copy/layout through `html-graphic-render` after the image is selected |
| Animated exact graphic or timed overlay | HyperFrames for animation; HyperFrames or FFmpeg for final video composition |
| Media sourcing or generation: images, icons, voiceover, music, SFX, captions | Generate through `ark-mcp` (Seedream, Seed Audio, `speech_to_text`); acquire authorized real assets per [Element identification](element-identification.md); finish, including grades and LUTs, with FFmpeg or HyperFrames. The upstream `media-use` skill is not installed; ignore its pointers inside vendored HyperFrames skills |
| Production stage review | HyperFrames Studio project through `studio_project.py` (`sync`, `stage complete` with its `status` and `check`) at every stage; pre-Studio canvas projects with `showcase.json` keep the `showcase-html` canvas |
| Interactive editing, assembly and final render of a production | HyperFrames Studio; `studio_project.py render` is the only authority for final files and writes the hash-bound render record; post work made elsewhere is placed in Studio and rendered. Skills stay local; no `hyperframes skills` installs; `publish`, `cloud`, `lambda`, `cloudrun` and other account commands only on explicit request |
| Ad-hoc media comparison, also an optional look at a Studio project's elements, audio or candidate takes (never a gate) | `showcase-html --quick`; `media-review` only for an explicitly requested OS player or unavailable browser |
| Mermaid system/process diagram | `design-doc-mermaid` when available; cinematic blocking requests use `blocking-map` |
| Reference-led video adaptation or remake | `template-factory` uses direct source-video reference by default and storyboard on explicit request; verify the complete input combination before supporting assets. Inspiration-only footage stays on the inspection path |
| Reference soundtrack analysis | Native audio input or capable local audio model first; available audio-understanding tools such as `ark-mcp` `seed_audio_understand`, or documented human listening, when needed. MCP or local ASR/separation may assist; neither is mandatory or a substitute for soundscape perception. Honor explicit offline constraints; record tool provenance and leave only unsupported claims unresolved |

Static identity sheets retain `seedream-character-sheet`. Installing
`seedance-character-sheet` does not add Studio video canon support or authorize
generation. Do not put MP4 in an image-only `selected_variant`.

Deterministic HTML/CSS/SVG is a production route, not a provider fallback. In
this workspace, that shorthand means one HTML entrypoint with project-local CSS
and SVG dependencies; standalone CSS or SVG is not a renderer entrypoint.
Choose it when exact copy, alignment, repeated brand assets, safe areas, or
transparent geometry are the primary fidelity risk. It does not create a model
prompt or provider operation. A hybrid retains normal generation evidence for
its synthesized image layer and a separate deterministic render record for its
exact graphic layer.

## Capability evidence

Resolve the actual tool schema/model binding before selecting operation, resolution, duration, reference roles/counts, or optional flags. A capability record contains model, source, verified_at, operations, parameter JSON Schemas, required_parameters, reference_roles, max_references, and supports_first_frame_with_reference_images. Recheck when the tool, binding, or operation changes; cached evidence is historical, not a live guarantee.

New regular Seedance 2.5 and covered Premium requests require `resolution: "480p"` and boolean
`draft: true` in every review mode. A connected schema that omits or rejects
either field is a capability/transport conflict to resolve before submission,
not permission to drop `draft` or submit plain 480p. An equivalent transport
must preserve both fields and the existing authorization, review and registry
gates. For other models follow the verified stage. Ordinary previews use evidenced settings and cannot be promoted.

The workspace default remains Seedance 2.5; legacy 2.0 may be selected for a verified capability such as an available lower-cost variant. Check ordinary generation, native Draft, and promotion limits separately for the exact selected model, operation, and transport. The current MCP schema can accept ordinary 4K on regular 2.5, while its native Draft preview is 480p and promotion is 1080p. Local schema acceptance alone does not prove account support. Preserve the required native Draft route, selected model and explicit pins. If no verified route satisfies delivery, surface the conflict before changing any requirement. A face in a shot is a QA concern, not an automatic model switch. Chaining does not override unsupported mixed frame/reference inputs.

Credential names are BYTEPLUS_MODELARK_API_KEY and BYTEPLUS_SEED_AUDIO_API_KEY. A transport may document compatibility aliases. Resolve secrets, region, and base URL at runtime; never serialize credentials into requests, fixtures, snapshots, or logs.

## Operation names

New requests set `operation` to the short verb, not the provider tool name: `generate` (the dominant value in existing registries), `edit`, `extend`, `generate_variations`, `text_video_to_audio`, `enhance`, or the legacy hyphenated `erase-subtitles`. `validate_request.py` checks `operation` against the `operations` list in the capability evidence, so a value must appear there. For a new Seedance profile, use the exact verified verb in [execution profiles](seedance-execution-profiles.md), including `text_to_video` when applicable. Resolve the provider tool from the bound destination. For hosted Seed MCP, discover models with the offered `ark_list_models` binding and invoke the supported provider operation directly in the foreground. Resolve the submission and status tools (for example `seedance_create_task` and `gen_task_get`) on the same connected provider, using its advertised namespace. Use a legacy job wrapper only when the connected schema offers it. Preserve the historical transport label and exact model pin. Existing records that carry a tool name such as `seedance_2_5_create_task` are read as-is; constrain the schema to an enum only after the legacy-registry migration preview.

## Directorial axes

For applicable character-performance work, first follow
[Performance direction](performance-direction.md), including prompt checks
and actual-take acceptance. Static camera choices do not exempt acting;
source-preserving edits inherit it. Static assets need no performance plan.

Read [seedance-reference.md](seedance-reference.md) when composing a generation-bound shot. Draft the event and its acceptance check directly with `seedance-prompt`. Select shot design or a specialist for requested coverage, a complex relationship or an observed failure.

Compose compatible source-motivated lighting, camera paths and custom looks
within the same interval; ordered palette, light or camera changes name their
scope and endpoints. Preserve approved continuity and explicit locks.
One or two camera moves is a simplicity heuristic, not a cap on requested or
delegated choreography; a held camera remains valid. Clarify genuine
simultaneous contradictions, not mere differences between scoped treatments.
Source-preserving edits and conform change only authorized `may_change` axes,
including any palette changes. Delegation supplies no generation approval or verified capabilities.
