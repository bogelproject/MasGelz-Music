# QRIS donation — v1.0.2

The exact owner-supplied PNG must be uploaded as `androidApp/src/main/assets/masgel_donation_qris.png`.

SHA-256: `a51310a44cc1edccd8ef1dc9150c91efecc317ee787911fe0c9f6630d5c7f51a`

Do not regenerate the QR, edit, crop, recolor, or re-encode the poster. The build checks the original SHA-256. A commit containing the asset triggers the signed candidate workflow with publish=false. All payment processing occurs outside the app; no donor data or amounts are recorded. Download uses Android CreateDocument to copy original bytes; no storage permission added. The thank-you action is not a payment confirmation.

Test Settings and About navigation, English/Indonesian, light/dark, full poster scan, original PNG save, cancellation, thank-you dialog, normal playback, and updater. Confirm merchant in payment app before paying. Do not publish until these pass.
