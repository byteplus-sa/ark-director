# Managed Virtual Portraits

Use a managed asset when the user selects one or the operation specifically requires one. A direct image or video reference uses the selected tool's upload flow.

1. For an existing asset, check its status, media type and project. Bind the active asset to the supported role.
2. For a new ModelArk Virtual Portrait of an invented character, use separate views of the same subject. Where available, call `ark_asset_create` with the subject and source files in the format the tool accepts. Reuse an existing group ID when appropriate.
3. Wait for an active result before binding `asset://<asset_id>`. Record the asset ID, project, source hashes and binding order for the production. Use the binding position in the creative prompt.

Delete an asset or group only on an explicit request. Inspect the exact target
and its contents first. Deleting a non-empty group also deletes its assets.
