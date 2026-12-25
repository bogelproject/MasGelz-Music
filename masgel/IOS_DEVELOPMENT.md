# MasGel Music for iOS — development

This branch targets iOS 15+ on iPhone and iPad, version 1.0.0 (build 1). Android main is not modified. WidgetKit extension targets iOS 17+.

Identifiers: app `com.bogelproject.music`; widget `com.bogelproject.music.widget`; app group `group.com.bogelproject.music`. Legacy internal namespaces and URL schemes remain deliberately for compatibility. No upstream associated-domain entitlement; configure a MasGel-owned domain only after its AASA file is available. Remote upstream Sentry startup is disabled; local crash recovery remains.

## Build gate

Use macOS ARM64, compatible Xcode and Java 25 (minimum 25.0.5.1), restore pinned dependencies using `python3 masgel/scripts/fetch-dependencies.py`, and run the `iosApp` Xcode scheme for a generic iOS Simulator destination with code signing disabled. A simulator build is not an installable iPhone IPA. Signed builds require separate provisioning for app and widget and the app group.

## Outstanding

- Verify simulator and physical-device build, deployment target and feature availability.
- Replace and review app icon assets, all visible upstream names, localization, iOS crash-consent settings and remaining external service configuration.
- Audit audio session, Now Playing, AirPlay, playback interruptions, login, lyrics, playlists, backup/restore, widgets, donation and update UX. Android-specific donation/update UI must not be assumed portable.
- Configure signing, privacy disclosures and provider permissions. Use only authorized music playback and distribution. Retain GPL-3.0 notices, contributors and corresponding source. Do not publish an untested build.
