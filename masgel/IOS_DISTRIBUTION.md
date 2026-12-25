# MasGel Music — iOS distribution

AltStore Classic and SideStore use one JSON source. This is not AltStore PAL or App Store distribution. Signing and refresh remain the user's responsibility. App Groups/widgets may be limited by free provisioning. The app, permission declarations and update flow must be tested on a physical iPhone before public release.

## Current first IPA

Keep the existing successful Codemagic IPA and SHA256SUMS.txt. No rebuild is needed solely to generate the source candidate. Download both artifacts (the checksum may be inside Codemagic's additional artifacts ZIP). Check out the ios-development branch and run Python 3.11+ from the repository root:

```sh
python3 masgel/scripts/generate-ios-source.py path/to/MasGel-Music-iOS-v1.0.0-unsigned.ipa --checksum path/to/SHA256SUMS.txt --date YYYY-MM-DD --output dist/masgel-altstore.json
```

Use the actual planned release date, not the placeholder. Future Codemagic device builds also generate a source candidate; the automatic date is the build date, so review it before publication. The generator reads the real Info.plist, device platform, file size and SHA-256 and checks the checksum. Requested capabilities are read from the app and widget entitlement files because unsigned executables may not contain entitlements; verify installation and permission matching in both clients. The source icon uses the existing shared logo; final iOS branding remains a separate task.

## Manual publication (after device tests and permissions/license review)

1. Create a GitHub draft release targeting the **exact commit that built the IPA**, with tag `ios-v1.0.0`. Do not use Android's `v1.0.0` tag.
2. Attach the original IPA using its exact filename, SHA256SUMS.txt, and corresponding GPL-3.0 source archive (including pinned dependency source and required build scripts/notices). Do not replace an existing version's binary.
3. Check the metadata, test installation, and review distribution rights and privacy. Publish as prerelease, not latest, for this initial testing version. Android's updater and release checks use Android version tags; do not rename or move the Android tags.
4. Confirm the public HTTPS IPA URL downloads the exact verified bytes. Commit the reviewed generated JSON at `masgel/ios/masgel-altstore.json` on ios-development only after the IPA is accessible.
5. Add the stable source URL in AltStore Classic / SideStore: https://raw.githubusercontent.com/bogelproject/MasGelz-Music/ios-development/masgel/ios/masgel-altstore.json . The URL is not live until step 4 is complete.
6. For subsequent versions, increase both marketing version and build number in iOS configuration; update hard-coded candidate build filename/checks in Codemagic accordingly. The generator preserves previous versions from the committed source. Never republish a version with different bytes. Verify both clients' refresh/update behavior.

No public release, source feed or automatic publishing is performed by the build. No signing secrets are required by the workflow. Release notifications are provided by compatible sideloading clients when the source is updated; an in-app iOS updater is not implemented.
