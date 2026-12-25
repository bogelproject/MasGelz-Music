#!/usr/bin/env python3
"""Restore the exact gitlinks missing from the GitHub source ZIP. Never overwrite existing source."""
from pathlib import Path
import json, subprocess, tempfile, shutil, os
root=Path(__file__).resolve().parents[2]
meta=json.loads((root/'UPSTREAM_VERSION.json').read_text())
def git(*args,**kw):return subprocess.check_output(['git',*args],text=True,**kw).strip()
for dep in meta['submodules']:
 dest=root/dep['path']; expected=dep['commit']; stamp=dest/'.masgel-pinned-commit'
 if dest.exists() and any(dest.iterdir()):
  if stamp.is_file() and stamp.read_text().strip()==expected:
   print('Present:',dep['path']);continue
  if (dest/'.git').exists() and git('-C',str(dest),'rev-parse','HEAD')==expected and not git('-C',str(dest),'status','--porcelain'):
   print('Git submodule present:',dep['path']);continue
  raise SystemExit(f'Refusing to replace existing {dest}. Check its contents manually.')
 dest.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
  checkout=Path(tmp)/'checkout'; subprocess.run(['git','init','-q',str(checkout)],check=True)
  subprocess.run(['git','-C',str(checkout),'fetch','--depth=1',dep['url'],expected],check=True)
  subprocess.run(['git','-C',str(checkout),'checkout','--detach','FETCH_HEAD'],check=True)
  if git('-C',str(checkout),'rev-parse','HEAD')!=expected:raise SystemExit('Dependency commit mismatch')
  shutil.rmtree(checkout/'.git');(checkout/'.masgel-pinned-commit').write_text(expected+'\n')
  if dest.exists():dest.rmdir()
  os.replace(checkout,dest)
  print('Restored:',dep['path'],expected)
