---
name: seedance-virtual-portrait
description: Prepare portrait references for Seedance. Use a supplied image or video, an existing managed asset, or a reusable Virtual Portrait for an invented character. Diagnose reference and provider errors.
---

# Seedance portrait references

Use the supplied portrait or footage directly in the selected route's supported reference role, including when real people appear. Respect any use limits the user specifies.

- **Direct input.** Use the selected tool's native upload or supported media URL. Keep the source, its role and its position in request order. Describe it in the prompt as `Image 1` or `Video 1` according to the tool's syntax.
- **Managed asset.** Reuse a supplied `asset://` reference when the selected operation supports it. Check the asset's project and active status. For a reusable invented character, ModelArk's [Virtual Portrait workflow](references/registration-and-ledger.md) can register individual views.
- **Provider response.** If the service rejects the request, report the exact error and request ID. Follow [rejection triage](references/rejection-triage.md). Preserve the original media. Only offer remediation supported by the actual response.
