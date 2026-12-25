# Update APK — MasGel Music

Use `bogelproject/MasGelz-Music` and application ID `com.bogelproject.music` permanently. Do not delete the signing key, change it, commit it, or send its passwords to others. Existing debug builds cannot be updated by the release APK (different application ID/signing).

## First build

Import the source into an empty repository (or a new branch if the repository already has content; do not force-push). Use GitHub Actions > MasGel Music Android > Run workflow > debug > publish false. Inspect the build log and install the debug artifact. Test features and integrations before release.

## Signing

Generate once on your computer: `bash masgel/scripts/generate-keystore.sh masgel-release.p12` (Windows: `powershell -File masgel/scripts/generate-keystore.ps1`). Keep a secure offline backup. Record the SHA-256 certificate fingerprint printed by `keytool -list -v`. Set these GitHub repository Actions secrets:

- `KEYSTORE_BASE64` (base64 of the PKCS12 file, not the file path; on Linux `base64 -w0 masgel-release.p12`; PowerShell `[Convert]::ToBase64String([IO.File]::ReadAllBytes((Resolve-Path 'masgel-release.p12')))`).
- `KEYSTORE_PASSWORD`, `KEY_ALIAS` (normally `masgel`), `KEY_PASSWORD`.
- `LASTFM_API_KEY` and `LASTFM_SECRET` if using your own Last.fm integration; audit remaining upstream service configurations first.
- Set Actions **variable** `RELEASE_CERT_SHA256` to the certificate fingerprint (64 hex characters, optional colons).

Run workflow with release, publish false. The build signs APK/AAB, verifies APK identity against expected certificate and generates `update.json`. Download the artifact and test installing and updating with a later version signed by the same key. AAB is not installable directly. Never use debug APK as a production release.

## Next versions

From root: `python masgel/scripts/set-version.py 1.0.1 2`. Both values must increase. Edit `masgel/RELEASE_NOTES.md` and `masgel/CHANGELOG.md`. Commit the changes. Run release with publish false, test, then publish true on main after confirming the repository is public and complying with GPL. The publishing job checks prior stable release metadata and refuses to overwrite a release. It uploads APK, AAB, update.json and a source archive including pinned dependencies. Ensure full corresponding source and notices are available for recipients.

The application checks the GitHub release list; tags must be `v1.0.0`, `v1.0.1`, etc., and APK asset must be `MasGel-Music.apk`. GitHub must supply an SHA-256 asset digest. The local updater checks SHA-256, package, current signing identity, and a higher Android version code; bypass UI has been removed. Stable releases only are supported by this release workflow. Keep previous releases and source available. Do not delete/recreate a release or reuse a code.

`update.json` is a generated metadata artifact, not a hand-edited control file or the actual APK updater endpoint. The script rejects unexpected signing certificate/application ID/version. Signed APK/AAB and metadata were generated successfully for v1.0.0. The tested candidate is from Actions run 51761430017 (artifact 17838339281, commit c3f30bc3720fce0073300161cd76d92a7dc1bf7881f57f041f5b553bcad5994c). Prefer promoting these exact tested binaries with their corresponding pinned source over rebuilding a different binary for publication. The stable v1.0.0 release is now published; the maintainer has reported a successful manual in-place v1.0.0 → v1.0.1 update (8/8 checks). The in-app GitHub update download/install test remains pending. See UPDATE_TEST_REPORT.md.
