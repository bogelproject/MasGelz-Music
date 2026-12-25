# iOS beta finalization status

The first unmodified iOS simulator and unsigned device IPA were built successfully according to maintainer screenshots. The newer changes below have not yet been compiled or tested on a physical device.

- Primary app icon is rendered at 1024 x 1024 from the existing MasGel vector mark in masgel/assets/logo.svg, with an opaque brand-purple square suitable for the iOS system mask. Existing alternative artwork remains pending review.
- Native iOS donation and update settings are wired into the shared mobile UI. QRIS assets are identical Git blobs to the approved Android poster; Codemagic verifies the original SHA-256. Export shares the original PNG bytes, not a screenshot. Payment is optional and is not verified or tracked.
- Donation reminder is local, requires 7 days and 10 foreground sessions, repeats no sooner than 30 days, and supports permanent opt-out. Only idle Home is eligible, and the reminder is suppressed if the update source is unavailable or a newer version exists. These guards are intentionally more conservative than Android. Update notifications are once per version and direct the user to settings; installation remains in the sideloading client.
- Remote upstream Sentry startup was disabled earlier; iOS onboarding now skips that consent page. Review remaining shared crash-reporting settings, upstream service endpoints, and privacy disclosures before public release.
- Backup export naming and diagnostic export naming have been adjusted for iOS. Internal package names, bridge notification names, widget kinds, and legacy deep links remain where required for compatibility. GPL-3.0 notices and contributor credits remain.
- Still required: final build, audit alternate icons and visible strings, external service permissions, background/lock-screen playback, account login, widget signing, Discord, backup restore, both localizations, reminders, and the AltStore/SideStore source on a real device. Publish only as an explicitly labeled untested beta if physical testing is deferred; no claim of full feature parity.

Use one manual Codemagic device workflow once the revision is ready. Do not publish the initial IPA as the final revised build. Android main is not part of these changes.
