from pathlib import Path
import re, json, xml.etree.ElementTree as ET
r=Path(__file__).resolve().parents[2];g=(r/'androidApp/build.gradle.kts').read_text();p=(r/'gradle.properties').read_text();u=(r/'androidApp/src/main/kotlin/com/metrolist/android/update/AppUpdateManager.kt').read_text();b=json.loads((r/'masgel/BRANDING.json').read_text()); assert 'applicationId = "com.bogelproject.music"' in g;assert 'minSdk = 26' in g;assert 'includeCrashReporting = false' in g;assert 'appVersion='+b['version_name'] in p;assert 'appVersionCode='+str(b['version_code']) in p;assert 'https://api.github.com/repos/bogelproject/MasGelz-Music/releases' in u;assert 'require(!skipVerification)' in u;assert '!verifyDigest(partial, asset.digest)' in u;assert 'if (archiveCode <= installedCode) return false' in u;assert 'MetrolistGroup/Metrolist/releases' not in u
count=0
for base in [r/'androidApp/src/main/res',r/'shared/src/commonMain/composeResources']:
 for f in base.rglob('*.xml'):ET.parse(f);count+=1
ET.parse(r/'androidApp/src/main/AndroidManifest.xml')
for f in (r/'masgel/scripts').glob('*.py'):compile(f.read_text(),str(f),'exec')
assert (r/'LICENSE').is_file();assert (r/'gradle/wrapper/gradle-wrapper.jar').is_file();print(f'PASS: branding, updater guards, {count} XML resources and Python syntax. Not an Android build.')

# The donation poster is the exact owner-supplied QRIS image. Fail closed if absent or altered.
import hashlib
qris = r / 'androidApp/src/main/assets/masgel_donation_qris.png'
assert qris.is_file(), 'Missing original donation QRIS asset; upload masgel_donation_qris.png first'
assert hashlib.sha256(qris.read_bytes()).hexdigest() == 'a51310a44cc1edccd8ef1dc9150c91efecc317ee787911fe0c9f6630d5c7f51a', 'QRIS image differs from the owner-approved original'
print('PASS: exact original donation QRIS image')
