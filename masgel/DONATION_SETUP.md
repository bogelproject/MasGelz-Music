# QRIS donation — v1.0.2

The exact owner-supplied PNG must be uploaded as `androidApp/src/main/assets/masgel_donation_qris.png`.

SHA-256: `a51310a44cc1edccd8ef1dc9150c91efecc317ee787911fe0c9f6630d5c7f51a`

Do not regenerate the QR, edit, crop, recolor, or re-encode the poster. The build checks the original SHA-256. A commit containing the asset triggers the signed candidate workflow with publish=false. All payment processing occurs outside the app; no donor data or amounts are recorded. Download uses Android CreateDocument to copy original bytes; no storage permission added. The thank-you action is not a payment confirmation.

Test Settings and About navigation, English/Indonesian, light/dark, full poster scan, original PNG save, cancellation, thank-you dialog, normal playback, and updater. Confirm merchant in payment app before paying. Do not publish until these pass.

## Optional reminder

Eligibility starts on first use of the revised v1.0.2 app after onboarding. Both 7 days and 10 foreground sessions are required. The count saturates at 10. At least 30 days must pass between shown prompts. Process lifecycle events count foreground sessions, not recompositions or rotation. Only an idle Home screen is eligible, after the startup update check completes. Active or buffering playback, Cast sessions, pending updates, release notes, continue-playback prompts and expired account notices block the reminder. TV/automotive UI does not display it. A short idle delay prevents immediate interruption. Opt-out disables future reminders until local app data is reset; the opt-out removes other reminder values. Only local scheduling preferences are used, excluded from Android backup/device transfer. No donor status is stored, including after the thank-you dialog. No test bypass in the production app.

Test scheduling at threshold boundaries with DonationReminderPolicyTest; on device check that the reminder does not appear prematurely or interrupt playback/update. Long-term timing requires real elapsed time; don't alter the device clock while signed in to accounts.

## Device test results

18/18 maintainer-reported checks passed on 2026-12-25. See [test report](DONATION_TEST_REPORT.md). Long-term reminder timing and opt-out still need device validation.
