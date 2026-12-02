# Submission

Focused reference for [Execution](execution.md). Read [the entrypoint](execution.md) for
mode selection and caller responsibilities.

- [Step 3 — Submit via MCP](#step-3--submit-via-mcp)
- [Step 4 — Poll for completion](#step-4--poll-for-completion)

## Step 3 — Submit via MCP

Persist the exact prompt snapshot and prepared operation in `task_ids.json`
before submission. Bind the completed review to its request hash, model, edit
mode, and change contract. Submit through the selected tool only after preflight.
This example uses the unified creator for a reviewed native 2.5 Draft. Resolve the selected exact model and edit operation against the connected schema before submission.

**MCP request structure** (submit through `ark_job_submit`, the default path):

```json
{
  "input": {
    "tool_name": "seedance_create_task",
    "arguments": {
      "input": {
        "prompt": "<full VFX prompt text from Step 1>",
        "videos": [
          {
            "kind": "url",
            "url": "<presigned source video URL>",
            "role": "reference_video"
          }
        ],
        "images": [
          {
            "kind": "base64",
            "data": "<base64-encoded character/location sheet>",
            "mime_type": "image/png",
            "role": "reference_image"
          }
        ],
        "model": "dreamina-seedance-2-5-260628",
        "omni_reference_task_type": "edit",
        "draft": true,
        "resolution": "480p",
        "generate_audio": true,
        "watermark": false,
        "return_last_frame": true,
        "execution_expires_after": 3600,
        "priority": 0,
        "safety_identifier": "<project>-<scene>-<shot>"
      }
    }
  }
}
```

Key parameters for VFX:

**Seedance 2.5 (default for full-duration edits):** use `seedance_create_task`
for the selected exact model with `omni_reference_task_type: edit` when its
connected operation supports source editing. Omit source-locked duration and
ratio fields. Resolve ordinary creation, Draft and promotion limits separately
under the [routing contract](../../../contracts/routing.md). A 4K delivery
request cannot switch the model or waive its required Draft.

- **`videos[].role = "reference_video"`** — the source clip to edit. This is
  what makes it a video-to-video (VFX) task rather than text-to-video.
- **`images[].role = "reference_image"`** — element references (character
  sheets, location sheets, prop sheets) for identity consistency.
- **Resolution and native Draft** — every new request on the previously covered native 2.5 bindings uses
  `resolution: "480p"` and boolean `draft: true` in every review mode, including
  edits, probes and variants. Resolve capability or transport conflicts without
  dropping `draft`. For a new binding use only its verified profile. An ordinary preview uses the evidenced resolution and cannot be promoted. After passing draft review and selection,
  promote to a supported delivery target. New 2.5 generations have no skip-draft
  override. Final requests require
  their own registration and request review, and final outputs require fresh QA.
  Evaluate face/detail fidelity in output QA; resolution is not a guarantee.
- **`generate_audio`** follows the supported audio route and explicit scope.
  Native generated audio is sufficient unchanged. Object Swap, Motion Transfer
  and Restyle do not require muting, extraction or post muxing; follow the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
- **`return_last_frame = true`** — returns the last frame image, enabling
  shot chaining for multi-shot VFX sequences.
- **`safety_identifier`** — set to `<project>-<scene>-<shot>` for
  traceability.

`ark_job_submit` returns an Ark job ID; the finished job result carries the
provider task ID (`cgt-...`). Store the task, shot, take, version, model,
status, intended asset path, and submission time in
`projects/<project>/task_ids.json` as soon as the provider ID exists and before
polling, and keep the Ark job ID beside it (`extensions.ark_job_id`). A local timeout never
authorizes a duplicate submission; resume the recorded task until terminal.

## Step 4 — Poll for completion

Poll `gen_task_get` in the foreground with `persist_output` off, waiting
the `recommended_poll_after_ms` from creation between calls:

```json
{"input": {"task_ids": ["<provider task ID from Step 3>"], "persist_output": false}}
```

Once the status is terminal and succeeded, persist the output once through a
background job:

```json
{
  "input": {
    "tool_name": "gen_task_get",
    "arguments": {"input": {"task_ids": ["<provider task ID from Step 3>"], "persist_output": true}}
  }
}
```

Task states transition through: `queued` → `running` → `succeeded` / `failed`
/ `cancelled` / `expired`.

Poll until the status is terminal:
- **`succeeded`** — proceed to Step 5. The response includes `artifacts` (the
  generated video, and optionally the last frame image if
  `return_last_frame=true`), `usage` (token counts, cost), and `settings`.
- **`failed`** — check the `error` field. Common causes: content safety
  rejection, invalid reference format, prompt too long. Report the error and
  retry guidance to the user.
- **`cancelled`** — the task was cancelled (manually or by timeout). Report
  and ask the user whether to resubmit.
- **`expired`** — the provider confirms terminal expiration. Record the evidence;
  an authorized new take requires a new prepared operation and reviewed request.
