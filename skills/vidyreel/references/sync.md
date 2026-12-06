# Sync Assets and My films

Use `connect ROOT` to bind the chosen folder and begin read-only sync. Use `pause ROOT`, `resume ROOT` or `sync ROOT` to control refreshes.

## What the customer sees

On first connection, confirm the private workspace location for this account and show the size of the initial download. Default to automatic sync for that workspace. Allow pausing, resuming and “sync now”. Automatically refresh on opening the workspace in the skill, before managing an existing film and after a successful dashboard write by the skill. Coalesce concurrent refreshes. During an active wait, refresh the affected film on status change. No always-running background process is required.

- **Assets** downloads each ready library asset once, including files uploaded through the website. A photo used by six films has one local copy. Pending uploads wait until ready.
- **My films** creates a stable folder for each draft and submitted film. Save the customer's brief verbatim as intent.md, file choices and their uses in assets.json, and the film ID, title, revision, latest service status and availability in film.json. Preserve customer wording and Markdown. Exclude internal instructions and generated file notes.
- The status filters are Drafts, In progress and Ready. Keep the same folder even when a title or status changes. A successful API creation first appears as queued. Sync never manufactures a dashboard draft. A finished video is downloaded on request into that folder's downloads directory.
- Keep changes local during sync. Only an explicit request to create a new film can start generation. Existing dashboard drafts must be edited or submitted on the dashboard. Sync never creates a paid job, deletes a file, uploads an unrelated file or silently changes either side of a conflict.

Example result after a refresh

> Downloaded 2 new assets and refreshed 3 film briefs. Garden party recap has edits here and online. Both copies are available for review.

## How to reconcile

1. Verify the account using GET /me before reading project data. Bind the workspace to its opaque account ID. Stop on an account mismatch. Keep the sync index, last successful cursor and hashes under .vidyreel/ with private permissions. Never put credentials or signed URLs there. Prevent simultaneous writers.
2. Start GET /sync without a cursor for a consistent first snapshot. Follow every page, then store the checkpoint for incremental refreshes. Download missing ready assets through the authenticated content endpoint. Use sanitized local names, preserve the extension, reject traversal and symlinks, and disambiguate collisions with a stable ID suffix. Preserve the original display name in the index. Never use a remote filename or film title as a raw path.
3. Match by remote ID, then compare SHA-256 and byte length. A known shared asset can be referenced by multiple films with different uses. If an uploaded local script is already linked and unchanged, reuse its verified path for that film. Keep scripts available in the shared library for other films. Do not infer associations by title alone.
4. Read the project detail and resolve its asset IDs before applying a film revision. If the detail changed during transfer, refetch it. For an older film without a recoverable original brief, record that fact and preserve any local intent. Never fabricate a prompt. A submitted film's original intent and any later change request must stay distinct. Store later change requests under updates/ by revision when available.
5. Download into private temporary files, verify size and digest, then replace unchanged copies atomically. Recheck local hashes immediately before replacement. Persist a resumable journal. Advance the checkpoint only after all changes in the batch have been saved or explicitly recorded as conflicts. Retry interrupted pages safely. Expired cursors require a fresh snapshot with the same conflict rules.
6. Report additions, refreshes, pending uploads, local edits, conflicts and missing permissions. Offline work can continue with the last successful sync time visible. Never describe cached status as current.

| Since the last successful sync | Action |
|---|---|
| Remote changed, local unchanged | Refresh the local copy. |
| Local changed, remote unchanged | Keep the local edit and mark it unsent. |
| Both changed, same content | Mark them in sync. |
| Both changed differently, or an unlinked local file occupies the destination | Keep local work and store the remote version separately under .vidyreel/conflicts/. Show a comparison before any merge or submission. |
| Local file missing after a previous sync | Flag it for restore. Never treat a local deletion as a remote delete. |
| Remote removed or detached | Mark the item removed or detached. Preserve local files and other film links. Never recreate it remotely on the next sync. |
| Failed verification, low disk space or revoked access | Leave the last good copy intact, pause the affected transfer and explain why. |
