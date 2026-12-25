#!/usr/bin/env python3
"""Fail-fast source checks, not an iOS runtime or dependency security audit."""
import hashlib
import json
import plistlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path

R = Path(__file__).resolve().parents[2]
C = R / "shared/src/commonMain/composeResources"
I = R / "iosApp"
K = R / "shared/src/iosMain/kotlin/com/metrolist/shared/ui/settings/IosMasgelPages.kt"
def require(condition, message):
    if not condition:
        raise SystemExit(message)

def main():
    expected = "a51310a44cc1edccd8ef1dc9150c91efecc317ee787911fe0c9f6630d5c7f51a"
    for path in [C/"drawable/masgel_donation_qris.png", C/"files/masgel_donation_qris.png", R/"androidApp/src/main/assets/masgel_donation_qris.png"]:
        require(hashlib.sha256(path.read_bytes()).hexdigest()==expected, f"QRIS checksum mismatch: {path}")
    resources=[]
    for folder in ("values","values-in"):
        names=set()
        for file in ("masgel_donation.xml","masgel_ios.xml"):
            root=ET.parse(C/folder/file).getroot()
            names.update(n.attrib["name"] for n in root)
        resources.append(names)
    require(resources[0]==resources[1],"EN/ID MasGel keys differ")
    referenced=set(re.findall(r"Res\.string\.(masgel_[a-z0-9_]+)", K.read_text()))
    require(referenced <= resources[0],f"Missing strings: {referenced-resources[0]}")
    config=(I/"Configuration/Config.xcconfig").read_text()
    require("PRODUCT_BUNDLE_IDENTIFIER = com.bogelproject.music" in config,"Wrong app ID")
    require("METROLIST_APP_GROUP_ID = group.com.bogelproject.music" in config,"Wrong group")
    widget=(I/"MetrolistWidget/MetrolistWidget.xcconfig").read_text()
    require("PRODUCT_BUNDLE_IDENTIFIER = com.bogelproject.music.widget" in widget,"Wrong widget ID")
    info=plistlib.loads((I/"Configuration/Info.plist").read_bytes())
    require("audio" in info["UIBackgroundModes"],"Background audio missing")
    require("com.bogelproject.music.automatic-backup" in info["BGTaskSchedulerPermittedIdentifiers"],"Backup task mismatch")
    require(any("masgel-auth" in item.get("CFBundleURLSchemes",[]) for item in info["CFBundleURLTypes"]),"OAuth scheme missing")
    for path in [I/"Configuration/iosApp.entitlements", I/"MetrolistWidget/MetrolistWidget.entitlements"]:
        ent=plistlib.loads(path.read_bytes())
        require(ent.get("com.apple.security.application-groups")==["$(METROLIST_APP_GROUP_ID)"],"App group mismatch")
        require("com.apple.developer.associated-domains" not in ent,"Unexpected associated domains")
    for path in (R/"masgel/scripts").glob("*.py"):
        compile(path.read_text(),str(path),"exec")
    require((R/"LICENSE").is_file(),"Missing license")
    print("PASS: QRIS, EN/ID strings, app and widget identity, audio, OAuth, plist, Python syntax and license")
if __name__=="__main__":
    main()
