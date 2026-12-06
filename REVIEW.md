# Release checks

1. Run local tests, build the package twice and compare digests. Check the [project API](skills/vidyreel/references/api.md) and [sync workflow](skills/vidyreel/references/sync.md) against a disposable account before release.
2. Run the release workflow from main. Verify the package attestation and attach the exact zip and manifest to the corresponding GitHub release with a v-prefixed version tag. Publishing requires separate approval.
3. Check the published version from a packaged installation. Test that an unapproved version, a changed archive or a missing attestation leaves the existing installation intact.

## Bilingual releases

Keep the English scripts canonical. Run `python3 -B tools/sync_scripts.py` after editing them so either GitHub skill folder works on its own. The build checks helper bytes, names, local links and version parity. Review both guides together when commands or permissions change. Verify and attach both ZIP files and both JSON manifests. Test each installed folder separately and confirm updates select only the matching edition.
