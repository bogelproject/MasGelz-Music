# MasGel Music — signed update test report

Date: 2026-12-25

## Scope

Maintainer-reported real-device manual installation of signed v1.0.1 (version code 2) over signed v1.0.0 (version code 1), without uninstalling. Same release application ID and signing identity. This is not an independently reproduced device test.

| Item | Reference |
|---|---|
| Base build | Actions run 51761430017; source c3f30bc3720fce0073300161cd76d92a7dc1bf7881f57f041f5b553bcad5994c |
| Base draft | Release ID 497160723; v1.0.0, subsequently published |
| Upgrade build | Actions run 51764306055, attempt 2, successful |
| Upgrade branch | test/update-v1.0.1 |
| Upgrade source | 789f91c253c5a3a9778e410f322629f73512229b1a3e40e73c18ff4093e0da4b |
| Upgrade artifact | 17841240118; MasGel-Music-release |
| Artifact SHA-256 | 641c249d57ebe7c0f19fb46a7903ad566d8300090921de47ec845780f8f25ce8 |

## Results (8/8 passed)

- Installed update without uninstalling.
- Version displayed as 1.0.1.
- YouTube Music session retained.
- Discord connection retained.
- Playlists and favorites retained.
- Listening history retained.
- Downloaded tracks retained.
- App settings retained.

## Outstanding gates

The manual install establishes in-place upgrade compatibility on the tested device. It does not establish the live GitHub Releases discovery/download/digest/installation flow. The v1.0.0 release is now public. The v1.0.1 release and provider-authorization/privacy review remain outstanding. To test live updates after approved publication, install v1.0.0 on a separate test device/profile and update to a newer published version, or use a later version with code greater than 2 on the current v1.0.1 installation. Do not downgrade or uninstall the current installation solely for testing. Keep the signing key unchanged.
