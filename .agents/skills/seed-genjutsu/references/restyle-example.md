## Worked example: terrace clip to claymation

Hypothetical explicit scene-image-off example, not a production result. Assume current edit
support, authorized source footage and an explicitly requested, approved
same-place environment image. The example image is optional in other requests.
Keep the original source with its audio and without frame adaptation.

Source: a 5 s, 16:9 locked-off clip. A woman with shoulder-length dark hair, a
navy jacket over a cream top and a small gold hoop earring sits at a small round
café table with a Paris street, a green plant and a wooden bench behind her.
She holds a red can in her right hand beside a white espresso cup, lifts it to
her lips at about 0:01, drinks until about 0:03, and sets it down by about
0:04.5. These are fictional source facts, not measured evidence.
Audio route: preserve the authorized original.

Environment image (Seedream text-to-image, 2048x1152, empty set, same place):

```text
Task:
Text-to-Image (T2I)

Subject:
Empty plasticine claymation miniature set of a Parisian café terrace seen from a fixed medium-distance camera: a small round café table with a thin brass rim in the lower-left foreground with one white espresso cup on it, a long curved wooden café bench behind the table, a potted green shrub pressed from clay leaves at the right edge, and a street of cream-coloured stone buildings with balconies, windows and shop fronts receding behind. Shop signs are coloured clay shapes. The set holds no people and no cans.

Style:
Handmade plasticine claymation: every surface, including the street, buildings, sky, shrub, bench and table, is modelled clay with visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen and slightly uneven hand-shaped edges.

Lighting:
Soft warm daylight key from frame left with gentle shadows, like a small tabletop set.

Composition:
Wide 16:9 frame matching a locked-off medium shot: table in the lower left, shrub at the right edge, street receding behind, pale clay sky above.

Constraints:
Quality: crisp sculpted clay detail
Negative: no people, no photograph, no live-action look, no readable text, no logos, no watermarks
```

Edit prompt, with the image bound as `@Image 1`:

```text
[Edit Goal]
Edit @Video 1. Replace the scene with the claymation café terrace from @Image 1, and restyle the woman and her props as plasticine claymation. Keep every subject, action, prop, set layout, camera and timing from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines the woman with shoulder-length dark hair in a navy jacket over a cream top, the red aluminium can in her right hand, the white espresso cup, the small round café table, the static camera, her poses and actions, and event order.

[Environment Reference Role]
@Image 1 guides the plasticine rendering of the terrace, bench, shrub, street and table. Keep their geometry and camera parallax from @Video 1. Use no people or extra objects from the image. The only objects on the table are the white espresso cup and red can from @Video 1, one of each.

[Edit Scope]
Replace the scene with @Image 1: the street, the buildings, the sky, the wooden bench, the shrub and the table are the modelled clay of @Image 1, with visible thumbprints and tool marks, in the same positions as the source. The woman, her navy jacket and cream top, her small gold hoop earring, the red can and the white espresso cup are also modelled in plasticine. One person appears in the foreground; the distant passers-by stay as tiny blurred clay figures. No lettering appears anywhere, including on the can.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of @Video 1: the can held at the start, lifted to her lips at about 0:01, drunk from until about 0:03, and set on the table by about 0:04.5. A slightly stepped stop-motion cadence still hits each of those poses on the beat.

[Content to Preserve]
Keep her identity cues, the can, the cup, the table position, the static camera and the whole performance from @Video 1.

[Style]
Plasticine claymation throughout: visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen, soft warm key light on a small tabletop set, and slightly stepped stop-motion cadence.

[Audio]
Keep the source sound and timing unchanged.
```

Parameters: `omni_reference_task_type: edit`, capability-verified audio handling,
`resolution: "480p"`, boolean `draft: true`, `watermark: false`;
`ratio` and `duration` omitted.

Review target, not a claimed result: all requested surfaces take the clay
medium while source place, geometry, performance and timing remain intact.
Measure returned duration and frame timestamps; neither this image nor a
frame-count recipe guarantees fidelity. Inspect the actual audio and sync;
no extraction or mux is required. A different route needs its own capability
check and review.
