#!/usr/bin/env python3
from pathlib import Path
import argparse,re,json
p=argparse.ArgumentParser();p.add_argument('version');p.add_argument('code',type=int);a=p.parse_args()
root=Path(__file__).resolve().parents[2]; props=root/'gradle.properties'; s=props.read_text()
if not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)',a.version):raise SystemExit('Use x.y.z stable version')
oldv=re.search(r'^appVersion=(.+)$',s,re.M).group(1); oldc=int(re.search(r'^appVersionCode=(\d+)$',s,re.M).group(1))
if tuple(map(int,a.version.split('.')))<=tuple(map(int,oldv.split('.'))) or not oldc<a.code<=2100000000:raise SystemExit('Both version and code must increase')
s=re.sub(r'^appVersion=.*$',f'appVersion={a.version}',s,flags=re.M);s=re.sub(r'^appVersionCode=.*$',f'appVersionCode={a.code}',s,flags=re.M);props.write_text(s)
for rel in ['masgel/BRANDING.json']:
 f=root/rel;d=json.loads(f.read_text());d.update(version_name=a.version,version_code=a.code);f.write_text(json.dumps(d,indent=2)+'\n')
(root/'masgel/version.properties').write_text(f'versionName={a.version}\nversionCode={a.code}\nminSdk=26\n')
print(f'{oldv} ({oldc}) -> {a.version} ({a.code})')
