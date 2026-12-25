# MasGel Music — Android

MasGel Music is a modified, GPL-3.0-licensed derivative of Metrolist v14.2.0. Maintained by MasGel Project. This source distribution is a **build candidate**, not a tested APK or production release.

| Setting | Value |
|---|---|
| App name | MasGel Music |
| Android application ID | `com.bogelproject.music` |
| Repository | `bogelproject/MasGelz-Music` |
| Version | 1.0.0 (1) |
| Minimum Android | 8.0 / API 26 |
| Base | upstream v14.2.0, see `UPSTREAM_VERSION.json` |

## Start here

1. Keep the original `LICENSE` and all notices. The original contributors are listed in the app under Open-source credits. This Android distribution retains upstream multiplatform source; desktop/iOS are not MasGel release targets.
2. For a local build, install Git, Python 3, JDK 25 and the Android SDK compatible with compile SDK 37.2, NDK 30.0.16248370 and CMake 4.1.2. Run `python masgel/scripts/fetch-dependencies.py` first (the source ZIP omits two Git submodules), then `python masgel/scripts/check-project.py` and `bash gradlew :androidApp:assembleStandardDebug`. Windows: `gradlew.bat :androidApp:assembleStandardDebug`.
3. For GitHub, use the **MasGel Music Android** workflow (`.github/workflows/build-android.yml`), select `debug`, and keep `publish` false. Read logs and download the artifact after a successful build. Never publish before testing.
4. Follow `masgel/UPDATE_GUIDE.md` for signing and release, and `masgel/UPSTREAM_SYNC.md` for source upgrades.

The updater uses the public GitHub Releases API and verifies the APK digest, package, signing identity and increasing version code. `update.json` is generated release metadata for maintainers and other consumers; the existing in-app updater reads GitHub's release API, not this separate file.

## Limitations before release

- Compilation, runtime testing, signing, APK and AAB generation are NOT verified in this distribution. The provided environment did not have JDK 25, Android SDK or network access. The source ZIP is not a complete offline build bundle: the two pinned source dependencies are restored from GitHub at build time; Gradle dependencies also require network or a cache.
- Branding, resources, theme defaults and About presentation were modified; all original screen layouts were not redesigned. Internal Kotlin namespaces, protocols and some compatibility strings intentionally remain upstream-named. Optional upstream Discord OAuth/RPC application identity, Cast, Listen Together server, Last.fm/other service integrations need their own configuration and review before public distribution. They are not represented as MasGel-owned services. Deep link scheme remains upstream-compatible and can conflict if both apps are installed. Do not ship upstream-specific credentials or identity as your own; configure or disable integrations first.
- Website, Telegram and privacy policy were not supplied; no invented URLs. Onboarding has a local draft disclosure, not a complete privacy policy. Supply a reviewed policy and own service IDs before publication. No AdMob or Firebase additions were made (branding-only scope).
- The updater does not require a server for public GitHub Releases, but a private repository cannot be anonymously queried. This package does not create/modify GitHub repositories or set secrets.
- YouTube Music uses unofficial integrations; check service terms and distribution requirements. Test background playback, Android 8/modern Android, downloads, backups, sign-in, player controls, notifications, widgets, accessibility and update paths on real devices.

Legal source: `LICENSE`, existing copyright headers, `masgel/CREDITS.md`, archived upstream documentation under `docs/`. Changes made 2026-12-25.
