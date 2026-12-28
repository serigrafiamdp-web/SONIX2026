#!/usr/bin/env python3
"""Verify reconstructed Workbench payloads against privately held historical archives."""
import argparse, sys, hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from build_workbench import ROOT, load_json, build, zip_files

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive_dir", type=Path)
    a=p.parse_args(); directory=a.archive_dir
    manifest=load_json(ROOT/"patches/manifest.json")
    base=directory/manifest["base_package"]
    for stage, info in manifest["stages"].items():
        files,_=build(base, stage)
        src=directory/info["source_archive"]
        assert hashlib.sha256(src.read_bytes()).hexdigest()==info["source_sha256"],str(src)
        if src.suffix==".zip":
            original=zip_files(src,strip_root=True)
            assert original==files,(stage,"member mismatch")
            print(stage,"exact member byte match",len(files))
        else:
            print(stage,"component hash checks passed; source was ADF (not a ZIP)")
    # Verify every archived original if present.
    for line in (ROOT/"docs/ARCHIVE_SHA256.txt").read_text().splitlines():
        digest,name=line.split("  ",1)
        path=directory/name
        if path.exists(): assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,name
    print("All stage checks passed.")
if __name__=="__main__": main()
