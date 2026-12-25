# MasGel Music — Android

MasGel Music is a GPL-3.0-licensed derivative of Metrolist v14.2.0, maintained by MasGel Project. This project is independent of the upstream developers and music service providers.

| Setting | Value |
|---|---|
| Application ID | `com.bogelproject.music` |
| Stable release | 1.0.1 (2) |
| Development version | 1.0.2 (3) |
| Minimum Android | 8.0 / API 26 |
| Source base | Metrolist v14.2.0 |
| Target distribution | Android |
| Updater | GitHub Releases |

## Features

Music search and playback, background playback, notifications, lyrics, playlists, favorites, account integration, local backup/restore and APK sharing. Discord Rich Presence uses the MasGel application identity. Last.fm retains upstream configuration; it is not a MasGel-operated service. The tested v1.0.2 candidate adds optional QRIS donations without payment tracking or donor data.

## Release status

The signed Android release candidate built successfully on GitHub Actions ([run 51761430017](https://github.com/bogelproject/MasGelz-Music/actions/runs/51761430017)). Maintainer-reported real-device testing passed the core release and Discord checklists. The first public release, [v1.0.0](https://github.com/bogelproject/MasGelz-Music/releases/tag/v1.0.0), is now available. The maintainer also reported 8/8 successful manual in-place upgrade checks from signed v1.0.0 to signed v1.0.1. See [test report](masgel/UPDATE_TEST_REPORT.md). [v1.0.1](https://github.com/bogelproject/MasGelz-Music/releases/tag/v1.0.1) is also public; the maintainer reported successful in-app update discovery and startup notification. The signed v1.0.2 candidate passed 18/18 maintainer-reported device checks ([donation test report](masgel/DONATION_TEST_REPORT.md)). Actual long-term reminder behavior, full in-app download/install, broader Android testing and external-service permissions/privacy review remain outstanding.

## Download

Download the official APK from [GitHub Releases](https://github.com/bogelproject/MasGelz-Music/releases). APKs are for installation; AABs are for supported distribution channels. Do not install untrusted or repackaged binaries.

## Build

Install Git, Python 3, JDK 25 and a compatible Android SDK (compile SDK 37.2, NDK 30.0.16248370, CMake 4.1.2). Restore pinned dependencies with `python masgel/scripts/fetch-dependencies.py`, run `python masgel/scripts/check-project.py`, then `bash gradlew :androidApp:assembleStandardDebug`. On Windows use `gradlew.bat`. The GitHub Actions workflow also provisions the SDK. See [build and release guide](masgel/UPDATE_GUIDE.md), [Discord setup](masgel/DISCORD_SETUP.md), [upstream maintenance](masgel/UPSTREAM_SYNC.md), [changelog](masgel/CHANGELOG.md), [privacy disclosure draft](PRIVACY.md), and [credits](masgel/CREDITS.md).

## Updates and compatibility

The Android updater checks GitHub Releases and validates the APK digest, package, signing identity and increasing version code. `update.json` is generated metadata, not the updater API. Retain the release signing key. The debug package and signing identity differ from release. Internal namespaces, some compatibility URI schemes and upstream multiplatform code remain; desktop and iOS are not supported MasGel release targets.

## External services and license

YouTube Music access uses unofficial integrations. Follow applicable service terms and only download or distribute content you are authorized to use. Optional integrations depend on their providers and applicable permissions. No affiliation or endorsement is claimed. The original GPL-3.0 license and notices remain in [LICENSE](LICENSE) and [credits](masgel/CREDITS.md); corresponding source and pinned dependencies must accompany binary distribution.
