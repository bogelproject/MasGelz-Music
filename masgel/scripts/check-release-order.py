import json, subprocess, sys,re
version,code=sys.argv[1],int(sys.argv[2]); current=tuple(map(int,version.split('.')))
# Enumerate every release; fail if any prior stable release lacks valid version metadata.
releases=json.loads(subprocess.check_output(['gh','api','--paginate','--slurp','repos/bogelproject/MasGelz-Music/releases?per_page=100'],text=True))
for release in (r for page in releases for r in page):
 if release['draft'] or release['prerelease'] or not re.fullmatch(r'v\d+\.\d+\.\d+',release['tag_name']):continue
 old=tuple(map(int,release['tag_name'][1:].split('.')))
 if current<=old:raise SystemExit('Version must exceed '+release['tag_name'])
 asset=next((a for a in release['assets'] if a['name']=='update.json'),None)
 if not asset:raise SystemExit('Prior stable release lacks update.json; audit manually')
 metadata=json.loads(subprocess.check_output(['gh','api','-H','Accept: application/octet-stream',f"repos/bogelproject/MasGelz-Music/releases/assets/{asset['id']}"],text=True))
 if metadata.get('package_name')!='com.bogelproject.music' or not isinstance(metadata.get('version_code'),int) or code<=metadata['version_code']:raise SystemExit('Invalid prior metadata or non-increasing version code')
