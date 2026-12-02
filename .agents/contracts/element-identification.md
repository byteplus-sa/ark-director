# Element identification

Identify visible elements during draft breakdown; approve required references before dependent production generation. Static asset prompts create canon and therefore do not require that same asset to be approved already.

| Category | Treatment |
| --- | --- |
| Characters | Use the selected portrait, reference footage or character sheet to keep a recurring character recognizable. Describe incidental people in text. |
| Screen-only people | Lock the visible call UI; describe moving callers and dialogue in text rather than attaching their character sheets as static screen content |
| Locations | Canonical location for recurring or geography-critical spaces; scene-level direction/keyframes for incidental settings |
| Held or operated props | Identify every object, then apply the threshold below; holding an object alone does not require generating a sheet |
| Screens and text | Use deterministic HTML-entrypoint graphics for exact copy/layout; use Seedream only for synthesized screen imagery, then finish exact UI/text deterministically |
| Brand/title cards | Deterministic card for exact typography, logo, product, price, or CTA geometry; preserve source logo rights and visual design |
| Audio | Separate reusable music/SFX/ambience when the requested workflow needs them; native video audio does not require a redundant audio generation |
| Wearables | Always-worn outfit items belong in character design; scene-variant wearables are separate assets when consistency is needed |

## Prop threshold

A branded, recurring (two or more shots), or story-critical object needs a
**locked reference**. Generic one-off cups, pens, food, or background furniture
can be directed in text. A scene-level keyframe is sufficient for a one-off
composition that needs visual review. Do not invent a new generation requirement
merely because an object is visible.

A locked reference is an approved local asset with a content hash — not
automatically a Seedream generation. Prefer acquisition over generation for
real brands and products (see below).

Held/operated canonical props remain separate from the character sheet. Reference only assets actually used by the shot; preserve exact canonical identity descriptors where applicable. Record unresolved required assets and defer their dependent generation.

## Emotional function

A story-critical prop, set piece or location may also carry an emotional job:
what the audience must feel when they see it. Record it as an optional
`emotional_function` in the element manifest and let it drive the design: fit,
scale, height, weight, texture, age and pattern. For example, a box sized so a
hand fits it tightly and reads as trapped, a high-backed chair that makes its
sitter read as a chess piece, or a room whose walls feel close because of a
near-black palette and one central ring on the floor. The field is a design
brief, not an identity descriptor: it never replaces the canonical identity
descriptors and never by itself makes an incidental object pass the prop
threshold. Branded and acquired assets keep their real design; their emotional
job is carried by framing and light instead.

## Brand, logo, and product acquisition

When the brief authorizes a real brand, logo, packshot, or labeled product:

1. **Reuse** an existing project asset if its content hash still matches the
   needed identity. Also search sibling projects for approved acquisitions of
   the same brand, for example
   `grep -l "source_url" projects/*/elements/*/*.md | xargs grep -il <brand>`.
   A brand site that gates its menu or catalogue behind a store picker or login
   may be unreachable by script, but a recorded `source_url` usually still
   resolves. Re-download from that URL into this project and confirm the SHA-256
   matches the sibling manifest. A match proves the asset is still current.
   Record both the source URL and the sibling manifest path as provenance. Never
   copy an approval or `selected_variant` across projects; the new project makes
   its own mode-authorized decision.
2. **Acquire** an official or authorized web/pack shot/logo when no usable local
   file exists — download into `elements/<element-id>/`, keep source copies under
   `refs/` when useful, and record provenance (source URL, download time,
   SHA-256) in the element manifest and/or `PROVENANCE.md`.
3. **Promote** the acquired file to the canonical asset name
   (`prop_…`, `screen_…`, `card_…`), set `source: web_download` or
   `user_supplied`, `generation: none`, and obtain a mode-authorized
   `selected_variant` / `approved` after visible identity and provenance review.
4. **Generate with Seedream only** when no usable real asset exists, the user
   requests a stylized or fictional substitute, or acquisition is blocked.

Do not invent a fake packshot or logo with Seedream when a downloadable official
or authorized reference is available. Trademark and rights remain with the brand
owner; keep acquired assets local to the production unless publishing is
explicitly authorized. Unknown or unauthorized brands stay de-identified in
analysis and may use placeholder descriptors until the user supplies or
authorizes real identity.

Acquired brand/product assets skip `prompt-review` and the default three-sample
Seedream set because there is no generation-bound prompt. They still require
local persistence, hashes, a manifest entry, and mode-authorized selection or
approval before dependent video use. Real-brand use still depends on the
brief's authorization; an agent's creative choice does not grant rights.

## Deterministic and hybrid static graphics

Use `html-graphic-render` when exact words, typography, logo placement, UI,
price/CTA treatment, safe areas, product order, or repeatable poster geometry
carry the design. Store the editable HTML entrypoint and its local CSS/SVG
dependencies beside the versioned PNG and
record `source: deterministic_render`, `generation: deterministic_html`, local
input and font hashes, canvas dimensions, background/alpha mode, renderer
version, and output hash. Validate the record against the
[render-record schema](../skills/html-graphic-render/references/render-record.schema.json).

Use Seedream for synthesized photography, characters, locations, illustration,
materials, or expressive textures. For a hybrid, approve the generated or
acquired text-free image first, bind its current hash as an input, and add all
exact copy and graphic geometry deterministically. The upstream generated layer
keeps its prompt/review/task evidence; the deterministic output keeps its render
record.

Deterministic graphics skip prompt-review, provider registration, and the
three-sample image default. They still require exact-copy, font, overflow,
dimension, alpha, thumbnail-legibility, provenance, and mode-authorized
selection checks. If both a white-background model reference and transparent
delivery cutout are needed, create and label separate files. Never globally
remove white from a product image when that would erase labels, highlights, or
internal white details.

## Reference footage and brand-ad inspiration

Obtain decodable media and inspect timestamped frames, adjacent frames or
playback before borrowing visual or motion choices. Transcripts, scripts and
articles are not picture evidence; sound requires actual auditory perception
or documented human listening. Keep uninspected ranges unresolved and respect
privacy and explicit offline constraints.

Inspiration-only footage stays on the inspection path. Translate observations
into original direction without binding the source or its frames. Route an
authorized adaptation or remake to `template-factory`: direct source-video
reference by default, storyboard only on explicit request. Before dependent
assets, verify selection and the complete simultaneous input combination.
Use footage supplied for inspection only as a planning reference.

Source footage defines only its selected timing, motion or staging role, not
automatic canon. Brand acquisition still governs locked logos and packshots.
Boards and their derivatives remain planning-only. Preserve source masters;
only separately approved derivatives may change source spans or formatting.

## Reference eligibility

Elements define persistent identity/design. Approved derivative panels define composition and continuity, which is written into prompt text; each records its source hashes, and a changed source hash makes the panel stale. Analysis sketches, blocking maps, and rough control boards remain analysis-only by default; translate their movement into text. Storyboard grids, panels and panel crops are never bound as Seedance references, because panel numbers and the sketch look leak into the video; bind element references and write the staging in prompt text. A keyframe used as a first or last frame is a separate full-colour frame built from element references, with its own selection and source hashes.
