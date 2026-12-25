#!/usr/bin/env python3
"""Generate an AltStore Classic/SideStore source candidate from a real device IPA."""
import argparse
import datetime as dt
import hashlib
import json
import plistlib
import re
from pathlib import Path
from zipfile import ZipFile

REPO = "bogelproject/MasGelz-Music"
BUNDLE = "com.bogelproject.music"
ROOT = Path(__file__).resolve().parents[2]
FEED = ROOT / "masgel/ios/masgel-altstore.json"
ICON = f"https://raw.githubusercontent.com/{REPO}/ios-development/iosApp/Assets.xcassets/AppIcon.appiconset/AppIcon.png"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_ipa(ipa):
    with ZipFile(ipa) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), "Duplicate ZIP entries")
        roots = [n for n in names if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", n)]
        require(len(roots) == 1, "Expected exactly one top-level app")
        main_path = roots[0]
        info = plistlib.loads(z.read(main_path))
        require(info.get("CFBundleIdentifier") == BUNDLE, "Unexpected bundle ID")
        require(info.get("CFBundleSupportedPlatforms") == ["iPhoneOS"], "Not a device IPA")
        version = info["CFBundleShortVersionString"]
        build = info["CFBundleVersion"]
        minimum = info["MinimumOSVersion"]
        require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid marketing version")
        require(re.fullmatch(r"[1-9]\d*", build), "Invalid build number")
        require(re.fullmatch(r"\d+(?:\.\d+){1,2}", minimum), "Invalid minimum OS")
        require(ipa.name == f"MasGel-Music-iOS-v{version}-unsigned.ipa", "Unexpected IPA filename")
        privacy = {}
        prefix = main_path.removesuffix("Info.plist")
        for n in names:
            if n == main_path or (n.startswith(prefix) and re.search(r"\.(?:appex|app)/Info\.plist$", n)):
                p = plistlib.loads(z.read(n))
                for k, v in p.items():
                    if re.fullmatch(r"NS.*UsageDescription", k):
                        require(isinstance(v, str) and bool(v.strip()), f"Invalid privacy text: {k}")
                        require(k not in privacy or privacy[k] == v, f"Conflicting privacy text: {k}")
                        privacy[k] = v
        require(z.testzip() is None, "Corrupt ZIP")
    return version, build, minimum, privacy


def generate(args):
    version, build, minimum, privacy = inspect_ipa(args.ipa)
    with args.ipa.open("rb") as f:
        sha = hashlib.file_digest(f, "sha256").hexdigest()
    checksum = args.checksum.read_text(encoding="utf-8").split()
    require(len(checksum) >= 2 and checksum[0].lower() == sha, "SHA256 mismatch")
    require(Path(checksum[1].lstrip("*")).name == args.ipa.name, "Checksum filename mismatch")
    # Unsigned binaries do not reliably embed entitlements. Declare requested
    # capabilities from the checked-in app and extension configurations.
    # The source must still be tested in the actual sideloading clients.
    entitlements = set()
    for p in (ROOT / "iosApp/Configuration/iosApp.entitlements",
              ROOT / "iosApp/MetrolistWidget/MetrolistWidget.entitlements"):
        entitlements.update(plistlib.loads(p.read_bytes()))
    entry = {
        "version": version, "buildVersion": build,
        "marketingVersion": f"{version} Beta ({build})",
        "date": args.date.isoformat(), "localizedDescription": args.notes,
        "downloadURL": f"https://github.com/{REPO}/releases/download/ios-v{version}/{args.ipa.name}",
        "size": args.ipa.stat().st_size, "sha256": sha, "minOSVersion": minimum,
    }
    app = {
        "name": "MasGel Music", "bundleIdentifier": BUNDLE,
        "developerName": "MasGel Project", "subtitle": "Music player for iOS",
        "localizedDescription": "MasGel Music for iPhone and iPad. Independent GPL-3.0 derivative of Metrolist. Requires compatible sideloading and user signing.",
        "iconURL": ICON, "tintColor": "#8B5CF6", "category": "entertainment",
        "versions": [entry],
        "appPermissions": {"entitlements": sorted(entitlements), "privacy": privacy},
    }
    if args.previous and args.previous.exists():
        previous = json.loads(args.previous.read_text(encoding="utf-8"))
        apps = previous["apps"]
        require(len(apps) == 1 and apps[0]["bundleIdentifier"] == BUNDLE, "Unexpected previous source")
        old = apps[0]["versions"]
        if old:
            require(tuple(map(int, version.split("."))) > tuple(map(int, old[0]["version"].split("."))), "Version must increase; never overwrite a published IPA")
            require(int(build) > int(old[0]["buildVersion"]), "Build number must increase")
        app["versions"].extend(old)
        # Retain permission declarations for older compatible versions.
        prior_permissions = apps[0]["appPermissions"]
        app["appPermissions"]["entitlements"] = sorted(entitlements | set(prior_permissions["entitlements"]))
        for k, v in prior_permissions["privacy"].items():
            app["appPermissions"]["privacy"].setdefault(k, v)
    result = {"name": "MasGel Music", "subtitle": "Official MasGel iOS beta source",
              "sourceURL": f"https://raw.githubusercontent.com/{REPO}/ios-development/masgel/ios/masgel-altstore.json",
              "iconURL": ICON, "apps": [app], "news": []}
    require(args.output.resolve() != FEED.resolve(), "Generate a candidate outside the live source path")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Candidate: {args.output}; {version} ({build}); {entry['size']} bytes; SHA256 {sha}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ipa", type=Path)
    parser.add_argument("--checksum", required=True, type=Path)
    parser.add_argument("--output", default=Path("dist/masgel-altstore.json"), type=Path)
    parser.add_argument("--previous", default=FEED, type=Path)
    parser.add_argument("--date", required=True, type=dt.date.fromisoformat)
    parser.add_argument("--notes", default="Initial iOS distribution candidate.")
    args = parser.parse_args()
    try:
        generate(args)
    except (ValueError, KeyError, OSError) as e:
        parser.exit(1, f"ERROR: {e}\n")
