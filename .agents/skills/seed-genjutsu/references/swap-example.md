## Worked example: hand-held can to product

Hypothetical example; no result evidence is attached.

Source: `@Video 1`, the 6 s, 16:9 source master of a static medium shot at a
café terrace. A woman in a denim jacket and gold hoop earrings lifts a red
aluminium soda can from the table with her right hand (frame-left) at about 0:01, drinks at 0:02–0:04 while her
fingers wrap the can's front, and sets it down at about 0:05. One can is
visible throughout; no cuts. Target: `@Image 1`, the approved packshot of
`@slim-can-black`, a matte-black slim 330 ml can with a copper ring-pull and a
vertical copper wordmark. Audio route: preserve the original.

```text
[Edit Goal]
Edit @Video 1. Change only the red aluminium soda can in the woman's right hand,
frame-left, to the @slim-can-black can from @Image 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines the woman, her denim jacket and
gold hoop earrings, her hand and mouth performance, the café terrace, the
static camera, the motion path of the can, occlusion relationships and event
order.

[Target Reference Role]
@Image 1 defines only @slim-can-black's slim shape, matte-black finish, copper
ring-pull and vertical copper wordmark. Do not use the image's background,
surface or studio lighting.

[Edit Scope]
Modify only the soda can. The entire video contains exactly one
@slim-can-black can. The original red can is fully replaced in every frame;
only the matte-black can appears. Do not modify the woman, her jacket,
earrings, hands, the table or the terrace.

[Timeline Inheritance]
The @slim-can-black can inherits every appearance, motion, occlusion and exit
of the red can, including timing, duration, path and speed changes: resting on
the table, the lift at about 0:01, the drink at 0:02–0:04 and the set-down at
about 0:05. Except for the can, keep all people, props, scene content, camera
movement and event order from @Video 1 unchanged.

[Contact and Occlusion]
The slim can is taller and narrower than the red can. Her right hand keeps its
size, position and finger count from @Video 1 and closes slightly further
around the narrower can from the lift to the set-down, covering the lower half
of the wordmark during the drink. Her lips meet the can's rim at 0:02–0:04. At
the set-down the can rests in the same spot with a soft contact shadow on the
tabletop.

[Content to Preserve]
Keep the woman's face, expression, gaze, hands, mouth movement, jacket and
earrings, the terrace, the static framing and the daylight direction from
@Video 1. The matte-black can takes the same warm daylight key from frame
left, with a soft copper highlight on the ring-pull. Real human skin with pores
and catchlights — never waxy, smoothed, or warped.

[Audio]
Keep the source sound and timing unchanged.
```

Submit with `omni_reference_task_type: edit`, `@Video 1` first and `@Image 1`
second, capability-verified audio handling, `resolution: "480p"` and boolean
`draft: true` for the first test. Inspect the unchanged audio and verify the
set-down sound lands at 0:05; no post pass is required.
