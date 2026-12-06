# VidyReel customer API v1

Use these routes only with a connected account. The sample names and IDs are fictional.

Base URL is `https://vidyreel.com/api/v1`. Use HTTPS, UTF-8 JSON and `Authorization: Bearer <project key>`. The exceptions are raw upload and download bodies. Send credentials only to this exact origin and API path. Refuse redirects. Keep credentials out of URLs and logs. Use the same private projects and asset library as the dashboard. The authenticated key determines the owner.

## Connection

Create, label, scope and revoke keys on [API keys](https://vidyreel.com/account/api). Copy a new key once into a private credential store. API keys cannot manage other keys. Verify with `GET /me`. A successful response includes scopes and current limits. For example,

```json
{
  "accountId": "account_example",
  "scopes": ["projects:read", "drafts:delete", "films:create", "films:download", "assets:read", "assets:write"],
  "limits": {"intentCharacters": 12000, "fileBytes": 26214400, "projectFiles": 20, "projectBytes": 104857600}
}
```

Use opaque IDs from responses. Lists accept `limit` (default 20, maximum 100) and `cursor`. Follow `nextCursor` until null. For each logical POST generate a fresh UUID in `Idempotency-Key`. Reuse it with the identical request after a lost response. Different content with the same key returns 409. Require the latest quoted project revision in `If-Match` for dashboard draft deletion. Read back state after a timeout before resending any write.

## Find and manage assets

| Request | Scope | Success |
|---|---|---|
| GET /assets | assets:read | 200 with items and nextCursor |
| GET /assets/{id} | assets:read | 200 with id, name, bytes, sha256, state and inUse |
| POST /assets | assets:write | 201 with a pending asset ID or 200 with a matching ready asset |
| PUT /assets/{id}/content | assets:write | 200 with the verified ready asset |
| DELETE /assets/{id} | assets:write | 204 for an unused asset, 409 if linked |

Declare each file with `name`, `bytes` and lowercase hexadecimal `sha256`. Send matching bytes as `application/octet-stream` to the content path. A repeat with the same bytes is safe. For an interrupted upload, inspect the asset before retrying. Reuse a verified matching file. Never replace an existing file just because its name matches.

Use PNG, JPG, JPEG or WebP for pictures, MP3, WAV, M4A, AAC, OGG, OGA or WebM for audio, and TXT or Markdown for scripts and notes. Default limits follow the dashboard at 25 MiB per file, 20 files and 100 MiB per project, and 1 GiB per account. Use current limits from the service. Keep selected names distinct. The reserved name `intent.md` is rejected as a new asset regardless of case.

## Films and existing dashboard drafts

| Request | Scope | Success |
|---|---|---|
| GET /projects | projects:read | 200 with items and nextCursor. Optional status filter. |
| GET /projects/{id} | projects:read | 200 with project details and ETag matching the revision |
| POST /projects | films:create | 202 with a new film ID, revision and status. Generation is queued immediately upon acceptance. |
| DELETE /projects/{id} | drafts:delete | 204 for an owned, unsubmitted dashboard draft. Linked files remain in the library. |
| GET /projects/{id}/status | projects:read | 200 with id, revision, status and retryAfterSeconds when pending |
| GET /projects/{id}/download | films:download | 200 video bytes or 206 for a byte range. 409 until released. |

List films created through either channel and existing dashboard drafts. List items contain id, title, revision, status and updatedAt. Details include intent and asset references. Older films may return a null intent when the original text is unavailable. Only the dashboard can create, edit and submit drafts. The API can read, sync or delete an unsubmitted dashboard draft. It has no draft creation, editing or separate submission endpoint for any account.

### Create a film with POST /projects

One authorized request starts generation. The server validates the full intent, selected assets, account eligibility and applicable charges. Acceptance saves the exact intent and queues one film together. A rejected request leaves no draft, order, queued job or charge. A successful response confirms acceptance only.

```json
{"id":"project_garden","revision":1,"status":"queued","statusUrl":"/api/v1/projects/project_garden/status"}
```

If the server declines creation, preserve local work, show the customer-facing reason and stop. Do not automatically resubmit.

A matching retry of an accepted request returns its original result. Reusing its key with changed content returns a 409 idempotency conflict. After an uncertain response, reconcile using the original key.

### Example create request

Read `intent.md` as UTF-8, stripping one leading byte-order mark if present. Save the content as a single string including line breaks. Use a JSON serializer. The intent must contain non-whitespace text, no NUL and at most 12,000 Unicode code points. Whitespace and line breaks count. Send no file object for the intent. Title is optional display metadata. Attachments are optional and refer to ready assets owned by the same customer.

```json
{
  "title": "The open gate",
  "intent": "Open on the red gate in garden.jpg.\nUse script.md verbatim. Keep the final invitation on screen long enough to read.",
  "assets": [
    {"id": "asset_garden", "use": "place"},
    {"id": "asset_script", "use": "script"}
  ]
}
```

Use `auto` when unspecified. Picture uses include `character`, `place`, `style`, `logo` and `as_is`. Audio uses include `music`, `sound` and `mood`. Text uses include `script` and `notes`. Put the full script in a separate script asset when needed. A field for every creative choice is unnecessary.

### Example status response

```json
{"id":"project_garden","revision":2,"status":"creating","retryAfterSeconds":60}
```

Possible states are draft, queued, preparing, creating, reviewing, ready, failed and cancelled. A draft belongs to the dashboard. Edit or submit it there. Stop polling a draft. Stop polling on ready, failed or cancelled. Download only a ready film. Resume using `Range` and the same ETag with `If-Range`. If the server returns 200, restart from the beginning. Verify content type, expected length and any supplied digest. Ignore directories in suggested filenames.

## Errors

Errors use the following shape.

```json
{"error":{"code":"intent_too_long","message":"Move the full script to a script file.","limit":12000,"actual":12001}}
```

| HTTP | Action |
|---|---|
| 400, 413, 422 | Fix the indicated request, size or file issue. Preserve the original brief. |
| 401, 403 | Check the key and scopes privately. Stop automatic retries. |
| 404 | Check the selected item. Missing and inaccessible records share this response. |
| 409, 412 | Explain the conflict and preserve local changes. Refresh the affected project when applicable. Never force an overwrite or repeat a rejected creation. |
| 429, 503 | Respect Retry-After. Retry reads with bounded delays. Preserve the original request key for a write. |

## Automatic workspace sync

The [sync workflow](sync.md) uses read-only requests. GET /me also returns a stable opaque `accountId` for workspace binding. Key rotation must preserve this ID.

| Request | Scope | Result |
|---|---|---|
| GET /sync | projects:read and assets:read | First page of the account change feed containing project and asset changes. |
| GET /sync?cursor={opaque} | Same | Continue a snapshot or fetch changes since the previous checkpoint. |
| GET /assets/{id}/content | assets:read | Ready original bytes with Content-Length, ETag and support for Range. Verify against the SHA-256 from asset detail. |

```json
{
  "changes": [
    {"type":"asset","id":"asset_garden","action":"upsert","state":"ready","name":"garden.jpg","bytes":82560},
    {"type":"project","id":"project_garden","action":"upsert","revision":2,"status":"ready","mediaAvailable":true}
  ],
  "nextCursor": null,
  "checkpoint": "opaque-account-checkpoint"
}
```

Use the nextCursor for remaining pages. Only the last page issues a checkpoint. Pass that checkpoint as the cursor on the next sync. Bind cursors to the owner and scope. Return 410 for an expired cursor. Include removals as `action: removed` and include changes to file links, readiness and film status even when the creative revision is unchanged. The feed supplies IDs and metadata only. Retrieve briefs and associations with GET /projects/{id} and digests with GET /assets/{id}. Detail includes the original customer intent, selected asset IDs and uses, mediaAvailable and, when applicable, separate revision change requests. Exclude internal notes, other accounts and temporary download credentials. An asset removal never authorizes deleting the user's local copy.
