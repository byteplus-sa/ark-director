# Woodblock print posters and series

Focused reference for `seedream-prompt`. Read [the entrypoint](../SKILL.md) for
mode selection, caller responsibilities, and the production gates that apply here.
This material is an optional print-direction recipe, not a separate skill: the
caller still owns current model capabilities, prompt review, reference
permissions, request registration, generation, persistence, and approval.

- [When this recipe applies](#when-this-recipe-applies)
- [Read the reference as visual evidence](#read-the-reference-as-visual-evidence)
- [Build one coherent print treatment](#build-one-coherent-print-treatment)
- [Design the subject and its world](#design-the-subject-and-its-world)
- [Keep a series cohesive and distinct](#keep-a-series-cohesive-and-distinct)
- [Prompt structure](#prompt-structure)
- [Visible-design review](#visible-design-review)
- [Optional Philippine folklore directions](#optional-philippine-folklore-directions)

## When this recipe applies

Use the engraved woodblock print treatment for an original poster, illustrated
print, or cohesive image series built from a supplied visual reference or a
text concept: folklore, mythology, creatures, or other subjects rendered with
flat ink shapes, fine contour hatching, aged paper, dramatic silhouettes, and
miniature landscapes.

Do not apply it to animation, collage assembly, photorealism, character
turnarounds, or exact typography and graphic layouts. Exact lettering, seals,
logos, and pixel geometry belong to deterministic finishing; do not spend
generation on reproducing reference text. Without references, return a
text-only prompt and no `@Image` bindings. Do not invent a seed, parameter,
price, approved identity, or reproducibility guarantee. If a referenced image
is missing or unreadable, request it and leave its visible details unresolved;
offer a text-only alternative from supplied text without claiming a match to the
unavailable image.

## Read the reference as visual evidence

Extract what is actually visible: dominant pigment colors, flat versus modeled
shading, contour density, hatching, texture, scale contrast, border treatment,
and negative space. Translate those into observable directions. A reference
can guide style without importing its creature, architecture, lettering,
national setting, or signature.

For a new subject, bind the reference explicitly:

> @Image 1 supplies palette, engraved ink treatment, paper texture, and
> composition rhythm only. The subject and setting below define new content.

For an existing subject, assign its image a separate identity role and preserve
the supplied anatomy, clothing, distinguishing features, and requested setting.
Number images in their actual input order and restate each binding where it
applies. Do not assume the first input is always a style reference.

## Build one coherent print treatment

Use the following as an adaptable recipe when it matches the brief:

> Saturated vermilion ground, jade and turquoise cloud or wave ribbons, deep
> indigo and charcoal silhouettes, ivory highlights, delicate gold contour
> lines, and dense engraved hatching. Flat carved ink shapes, subtle print
> misregistration, fibrous aged paper, and a narrow weathered gold-paper border.

Describe gold as printed color unless the user requests metallic material.
Keep light as stylized pigment and edged contours; avoid accidental glossy 3D,
photographic depth of field, or plastic surfaces in a flat-print brief. Limit
texture so eyes, hands, limbs, and silhouettes remain readable.

Adapt the colors and framing to the supplied reference or user instructions.
The vermilion/jade/gold recipe is an option, not a mandatory palette. Do not
automatically add a border to borderless art.

## Design the subject and its world

**State distinguishing anatomy before ornament.** Describe the head, torso,
limbs, posture, expression, and any story-defining object. Put one dominant
subject against a clear silhouette, then add the smaller landscape that
establishes its setting and scale.

Use a strong diagonal, asymmetrical pose, curling sky or wave movement, and
foreground/background scale contrast when the reference supports them.
Miniature architecture can occupy the lower third; it should support the
subject instead of competing with it. A tiny spirit can remain tiny: do not
make every folklore creature a colossal monster just to match a reference.

Ground cultural details in supplied descriptions or verified information. Do
not invent sacred meanings or label an artistic interpretation as a
definitive traditional depiction. The print treatment applies to any culture;
the Philippine directions below are optional and listed separately.

## Keep a series cohesive and distinct

Repeat the same shared style block verbatim across the series. Keep aspect,
paper treatment, border, contour vocabulary, and intended detail density
consistent, unless the user requests variation.

Change the defining subject, pose, setting, environmental motif, and silhouette
for each poster. For example, use smoke and roots for a tree giant, wings and
open sky for a flying creature, and coils and waves for a sea serpent. Do not
produce the same monster with recolored clothing or six nearly identical poses.
Separate posters each receive a self-contained prompt, not a collage
instruction. If the user wants an ensemble, specify the actual arrangement and
relative scale without implying multiple output files.

The number of subjects and the number of stochastic samples are different.
Return the requested number of distinct designs. Leave sampling to the caller;
its default applies only when the user has not specified a sample count.

## Prompt structure

Use relevant sections in this order; omit empty sections:

```text
Task: Create an original [subject] illustrated art poster.
References: [Actual ordered bindings, or omit for text-only generation.]
Subject: [Distinct anatomy, pose, expression, and defining object.]
Setting: [Culturally grounded landscape and scale cues.]
Style: [Shared print treatment, palette, hatching, paper, and border intent.]
Lighting: [Stylized pigment sources and edge colors.]
Composition: [Orientation, silhouette, focal hierarchy, and landscape placement.]
Constraints: [Essential anatomy, framing, opaque/transparent background intent,
and text-free artwork when appropriate.]
```

Use positive visible direction first. Add short exclusions only to prevent a
specific failure, such as a horse-headed human becoming a four-legged horse.

## Visible-design review

Inspect each candidate for:

- Correct identity, limb count, hands/feet, connected or separated anatomy,
  and the requested object.
- Readable silhouette and focal subject at thumbnail size.
- Consistent flat ink, contour hatching, pigment palette, and paper treatment.
- Appropriate landscape details and relative subject scale.
- Complete framing, intentional border, and no accidental lettering or seals.
- Distinct subjects and compositions across the collection.

Report visible deviations. A prompt instruction is not evidence that a
generated candidate obeyed it. For a correction, preserve the source and
describe the narrow visible change required; do not silently redesign a whole
collection.

## Optional Philippine folklore directions

Use these optional creative directions only for a requested Philippine
subject. Use the user's variant or verified cultural sources when a precise
folklore claim matters. Do not present these visual descriptors as universal
canon.

| Subject | Distinguishing visual direction | Composition motif |
| --- | --- | --- |
| Kapre | Hairy tree-dwelling giant, broad face, glowing cigar, seated in a balete tree | Roots and curling smoke above a small town |
| Aswang | Gaunt nocturnal shapeshifter with connected humanoid body and lupine features | Crouched roof silhouette, wind and moon |
| Manananggal | Female upper body with bat wings and separated lower half | Airborne silhouette above a coastal settlement |
| Dwende | Small elderly bearded spirit, salakot and staff in this interpretation | Earth mound and enormous roots establishing small scale |
| Tikbalang | Horse head and mane on a human torso, two human arms with fingers, two support legs with hooflike feet | Upright figure among bamboo and balete roots |
| Bakunawa | Long serpentine body, horned head, fangs, mane, and overlapping scales | Rising coils and waves around a luminous moon |

For these optional interpretations, keep Aswang's whole body connected and
Manananggal's upper and lower halves distinct. Render the separation as
stylized ink shapes when the brief calls for non-graphic folklore artwork.
Keep Tikbalang's human chest and arms explicit; a generic dragon or horse
description loses its identity. Do not reuse a style reference's own monster or
city.

Possible Philippine setting cues include miniature bahay na bato houses,
capiz windows, nipa roofs, coconut palms, bamboo, rice fields, coastal boats,
and river curves where appropriate. Choose only details that fit the particular
scene rather than inserting every cue into every image.
