# MasGel Music v1.0.2 — donation and regression test report

Date: 2026-12-25 (Asia/Jakarta)

## Provenance
- Tested source: 866bc4028784aa22ae74505771b9d0542830d22a89c5ab5c50816e4ee6a707f8
- Successful signed build: https://github.com/bogelproject/MasGelz-Music/actions/runs/51771190769
- Artifact: 17843732668 (MasGel-Music-release)
- Artifact ZIP SHA-256: 9db79edbabe597c144650333c318fa0aca163f66324836f7259791d03a7ecc1c

## Maintainer-reported real-device results: 18/18 passed

- [x] Installed v1.0.2
- [x] Donation in Settings
- [x] Donation in About
- [x] Fullscreen QRIS view
- [x] QRIS scan
- [x] QRIS download
- [x] Downloaded image opens
- [x] I have donated button
- [x] Thank-you dialog
- [x] Dark theme
- [x] Light theme
- [x] Indonesian
- [x] English
- [x] Normal music playback
- [x] YouTube Music login retained
- [x] Discord Rich Presence works
- [x] Data and settings retained
- [x] No donation prompt before eligibility

## Remaining checks
- The seven-day/ten-session prompt, repeat interval, permanent opt-out and suppression during active playback or update dialogs have not yet been confirmed on device. No early prompt was observed.
- The full public in-app updater download, digest/signature check and installation have not been explicitly reported as passed. Discovery and the new-version popup were reported working for v1.0.1.
- Additional Android devices and privacy/external-service authorization review remain outstanding.

These are maintainer-reported results, not independently reproduced tests. A draft release must use the exact tested artifact, not a rebuild. Publication is a separate maintainer decision.
