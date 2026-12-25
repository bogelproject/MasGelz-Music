# Changelog

## 1.0.2 (3) — tested candidate

- New optional Android donation page in Settings and About, with the original QRIS poster.
- View QRIS, download the original image via Android file picker, and show a thank-you dialog.
- Optional local reminder: first eligible after 7 days and 10 foreground sessions; at least 30 days between prompts, with permanent opt-out. Suppressed during playback, startup update checks, pending updates and other busy states.
- No amount, donor identity, donation history, transaction verification or payment backend. All features remain free.
- Original QRIS asset uploaded and hash verified; signed build successful; maintainer reported 18/18 device checks passed. Long-term reminder behavior remains unverified on device.

## 1.0.1 (2) — published

- Signed maintenance update; manual in-place upgrade 8/8 passed. User reported the new-version popup and update settings detection work.

## 1.0.0 (1) — 2026-12-25 — published

- MasGel Music Android identity, package, launcher icon, purple branding and About logo.
- Home identity card, revised navigation/player defaults, settings and component shapes.
- Cleaned visible legacy branding across translations; fixed shared APK filename and package validation.
- Own Discord application ID, OAuth callback and Rich Presence; Last.fm defaults retained.
- GitHub updater validates APK digest, package, signing identity and increasing version code.
- Release build produces signed APK, AAB and update metadata.
- Debug and signed release builds successful; maintainer reported 14/14 debug, 10/10 release and 8/8 Discord checks passed.
- Signed v1.0.0 → v1.0.1 manual in-place upgrade: maintainer reported 8/8 checks passed, with accounts and local data retained.
- Public v1.0.0 release confirmed. Pending: full in-app GitHub update download/install test, broader device testing, privacy and external-service authorization review.
