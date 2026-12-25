# Update source from upstream

Two separate update paths: versioning/releasing the MasGel APK (`UPDATE_GUIDE.md`) and updating the original upstream source (this guide).

For durable Git history, prefer cloning the original repo at the recorded tag and applying the supplied `MasGel-Music-rebrand.patch` from the separate toolkit, rather than uploading the ZIP into an unrelated repository:

```sh
git clone --branch v14.2.0 https://github.com/MetrolistGroup/Metrolist.git MasGelz-Music
cd MasGelz-Music
git remote rename origin upstream
git switch -c masgel-main
git apply --check /path/to/MasGel-Music-rebrand.patch
git apply --index /path/to/MasGel-Music-rebrand.patch
git commit -m 'MasGel Android rebranding'
```

If the patch doesn't apply, stop and inspect differences (archive and clone may differ in generated files or metadata). Do not force. If starting from the full source ZIP, keep this patch and `UPSTREAM_VERSION.json` as the reference baseline; do not merge unrelated histories blindly. Reconstruct a branch as above and port any additional MasGel commits, preserving both histories. Never overwrite an existing remote. To update with upstream ancestry, run `bash masgel/scripts/sync-upstream.sh <actual upstream tag>`. This creates a local sync branch and a non-committed merge. Resolve conflicts manually; audit incoming upstream workflows, remote endpoints, theme, logos, package, version, signature and original credits before committing. Never automatically publish upstream changes. Refresh the recorded upstream tag/commit and exact submodule SHAs, then restore dependencies and build/test on devices. The upstream release tag is not MasGel's release tag. Maintain the MasGel version independently.

Do not use automatic global namespace replacement. Internal Kotlin packages and protocol identifiers are kept for compatibility; `applicationId` controls install identity. Old upstream CI files are archived under `docs/upstream-workflows`; do not reactivate them.
