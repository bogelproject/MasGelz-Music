#!/usr/bin/env python3
"""Create update.json from a signed APK and verified metadata (does not sign)."""
import argparse,hashlib,json,re,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('apk',type=Path);p.add_argument('--repo',required=True);p.add_argument('--version',required=True);p.add_argument('--code',required=True,type=int);p.add_argument('--expected-cert',required=True);p.add_argument('--apksigner',default='apksigner');p.add_argument('--apkanalyzer',default='apkanalyzer');p.add_argument('--output',type=Path,default=Path('update.json'));a=p.parse_args()
assert a.apk.name=='MasGel-Music.apk' and a.apk.is_file()
assert re.fullmatch(r'[\w.-]+/[\w.-]+',a.repo) and re.fullmatch(r'\d+\.\d+\.\d+',a.version) and a.code>0
cert=a.expected_cert.replace(':','').lower();assert re.fullmatch(r'[a-f0-9]{64}',cert)
text=subprocess.check_output([a.apksigner,'verify','--print-certs',str(a.apk)],text=True)
certs=re.findall(r'certificate SHA-256 digest:\s*([a-fA-F0-9]+)',text);assert [x.lower() for x in certs]==[cert],'Unexpected signer'
for field,want in [('application-id','com.bogelproject.music'),('version-name',a.version),('version-code',str(a.code))]:
    actual=subprocess.check_output([a.apkanalyzer,'manifest',field,str(a.apk)],text=True).strip();assert actual==want,(field,actual,want)
with a.apk.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
result={'app_name':'MasGel Music','package_name':'com.bogelproject.music','version_name':a.version,'version_code':a.code,'force_update':False,'download_url':f'https://github.com/{a.repo}/releases/download/v{a.version}/MasGel-Music.apk','sha256':digest,'certificate_sha256':cert}
a.output.write_text(json.dumps(result,indent=2)+'\n');print(a.output)
