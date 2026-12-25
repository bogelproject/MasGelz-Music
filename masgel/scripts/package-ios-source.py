#!/usr/bin/env python3
"""Package the exact checked-out Git source plus restored pinned dependency trees."""
import gzip
import json
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DIST=ROOT/"dist"
def main():
    DIST.mkdir(exist_ok=True)
    head=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    meta=json.loads((ROOT/"UPSTREAM_VERSION.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        tar=Path(tmp)/"source.tar"
        subprocess.run(["git","archive","--format=tar","--prefix=MasGel-Music/","-o",str(tar),head],cwd=ROOT,check=True)
        with tarfile.open(tar,"a") as out:
            for dep in meta["submodules"]:
                path=ROOT/dep["path"]
                stamp=path/".masgel-pinned-commit"
                if not stamp.is_file() or stamp.read_text().strip()!=dep["commit"]:
                    if not (path/".git").exists():
                        raise SystemExit("Missing verified dependency: "+dep["path"])
                    actual=subprocess.check_output(["git","-C",str(path),"rev-parse","HEAD"],text=True).strip()
                    dirty=subprocess.check_output(["git","-C",str(path),"status","--porcelain"],text=True).strip()
                    if actual!=dep["commit"] or dirty:
                        raise SystemExit("Unexpected dependency revision or local modifications")
                def filter_file(member):
                    if ".git" in Path(member.name).parts:
                        return None
                    return member
                out.add(path,arcname="MasGel-Music/"+dep["path"],filter=filter_file)
        with tar.open("rb") as src, gzip.open(DIST/"MasGel-Music-iOS-source.tar.gz","wb") as dst:
            shutil.copyfileobj(src,dst)
    (DIST/"BUILD_COMMIT.txt").write_text(head+"\n")
    print("Source archive prepared for "+head)
if __name__=="__main__":
    main()
