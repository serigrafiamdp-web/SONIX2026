#!/usr/bin/env python3
"""Generate an offset-write JSON delta for same-size or appended binary files."""
import argparse, json, hashlib
from pathlib import Path
def sha(b): return hashlib.sha256(b).hexdigest()
def make_delta(a,b):
    if len(b) < len(a):
        raise ValueError("Target must be as long as the base or longer")
    writes=[]; i=0
    while i < len(a):
        if a[i] == b[i]:
            i += 1; continue
        j=i+1
        while j<len(a) and a[j]!=b[j]: j+=1
        writes.append([i,b[i:j].hex()]); i=j
    if len(b)>len(a): writes.append([len(a),b[len(a):].hex()])
    return {"base_size":len(a),"base_sha256":sha(a),"target_size":len(b),
            "target_sha256":sha(b),"writes":writes}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("base",type=Path);p.add_argument("target",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    d=make_delta(a.base.read_bytes(),a.target.read_bytes())
    with a.output.open("x",encoding="utf-8") as f: json.dump(d,f,indent=2);f.write("\n")
if __name__=="__main__":main()
