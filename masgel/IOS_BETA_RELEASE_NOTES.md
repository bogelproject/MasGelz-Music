# MasGel Music iOS 1.0.0 Beta (build 2)

**Pre-release for evaluation only.** This revised build has not yet been tested on physical iPhone/iPad devices. Do not advertise stable feature parity.

- Native iOS app, iOS 15+ configured (widgets iOS 17+; actual compatibility pending).
- MasGel primary and alternative icon palettes; optional QRIS donation, local reminders, update settings and once-per-version prompts.
- AltStore Classic/SideStore source with version, size, checksum and declared permissions.
- Existing music playback, account, lyrics, Discord, casting and backup implementations are retained but not yet verified on device.
- Unsigned IPA: signing/refresh required. Widget/App Group support depends on provisioning. No App Store or AltStore PAL distribution.
- No paid features or donation tracking.
- GPL-3.0 derivative of Metrolist; retain upstream credits and corresponding source.
- Provider authorization, actual device behavior, privacy review and client permission matching remain to be confirmed.

## Build and release gate

Run the manual Codemagic workflow **MasGel Music iOS - Unsigned IPA** on ios-development. It performs source checks, generates the 18 alternative icon assets from the tracked MasGel primary PNG, archives source and pinned dependencies before compilation (the icon generator is included), builds, validates and packages IPA, then generates source JSON. For local Xcode runs, execute `python3 masgel/scripts/prepare-ios-icons.py` before asset compilation; it intentionally changes generated alternative PNGs in the local checkout only. Do not use the initial build 1 IPA as build 2.

Download IPA, SHA256SUMS.txt, masgel-altstore.json, MasGel-Music-iOS-source.tar.gz, BUILD_COMMIT.txt and build logs. Verify before draft release. Use tag ios-v1.0.0 at BUILD_COMMIT; publish as prerelease, not latest. Publish feed only after binary URL is reachable and verified. Manual publication is required; no auto release. Android main remains unchanged.

Provider permissions and distribution rights must be reviewed before public distribution. A successful build is not evidence of runtime behavior, security or legal compliance.
