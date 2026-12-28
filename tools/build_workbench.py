#!/usr/bin/env python3
"""Build a local Sonix Workbench ZIP using the user's own original base ZIP.
No network, no external dependencies. Verifies all input and output hashes.
"""
import argparse, hashlib, json, re
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check(data, digest, description):
    if sha(data) != digest:
        raise ValueError(f"SHA-256 mismatch: {description}")

def apply_delta(original, delta):
    if len(original) != delta["base_size"]:
        raise ValueError("Base size mismatch")
    check(original, delta["base_sha256"], "base component")
    out = bytearray(original)
    end = 0
    for offset, new_hex in delta["writes"]:
        new = bytes.fromhex(new_hex)
        if offset < end or offset > len(out) or not new:
            raise ValueError("Invalid/overlapping patch offset")
        out[offset:offset + len(new)] = new
        end = offset + len(new)
    if len(out) != delta["target_size"]:
        raise ValueError("Target size mismatch")
    check(out, delta["target_sha256"], "target component")
    return bytes(out)

def zip_files(path, strip_root=False):
    with ZipFile(path) as z:
        if z.testzip() is not None:
            raise ValueError("Corrupt ZIP")
        data = {}
        for member in z.infolist():
            if member.is_dir():
                continue
            name = member.filename
            p = PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts or "\\" in name:
                raise ValueError(f"Invalid archive path: {name}")
            if strip_root:
                if len(p.parts) < 2:
                    raise ValueError("Expected top-level Workbench folder")
                name = "/".join(p.parts[1:])
            if name in data:
                raise ValueError(f"Duplicate archive path: {name}")
            data[name] = z.read(member)
        return data

def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def build(base_zip, version):
    manifest = load_json(ROOT / "patches/manifest.json")
    stage = manifest["stages"][version]
    check(base_zip.read_bytes(), manifest["base_sha256"], "original ZIP")
    data = zip_files(base_zip, strip_root=True)
    patch = load_json(ROOT / stage["patch"])
    for name, delta in patch["files"].items():
        data[name] = apply_delta(data[name], delta)
    if stage["bank"] != "none":
        bank = manifest["banks"][stage["bank"]]
        bank_path = ROOT / bank["path"]
        check(bank_path.read_bytes(), bank["sha256"], "instrument bank")
        instruments = {n:b for n,b in zip_files(bank_path).items()
                       if re.fullmatch(r"Instruments/\d{3} .+\.instr", n)}
        if len(instruments) != 120 or any(len(b) != 502 for b in instruments.values()):
            raise ValueError("Invalid instrument bank")
        if set(instruments) & set(data):
            raise ValueError("Instrument name collision")
        data.update(instruments)
        path = "Instruments/.fastdir"
        data[path] = apply_delta(data[path], load_json(ROOT / bank["fastdir_patch"]))
    for name, note in stage["notes"].items():
        data[name] = (ROOT / note).read_bytes()
    return data, stage

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", choices=load_json(ROOT / "patches/manifest.json")["stages"].keys())
    parser.add_argument("--base", required=True, type=Path, help="Original Sonix_2.0_Workbench.zip")
    parser.add_argument("--out", required=True, type=Path, help="New local ZIP (must not exist)")
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Output already exists; choose a new file")
    try:
        data, stage = build(args.base, args.version)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(args.out, "x", ZIP_DEFLATED) as z:
            for name, payload in sorted(data.items()):
                z.writestr(stage["archive_root"] + "/" + name, payload)
        if zip_files(args.out, strip_root=True) != data:
            raise ValueError("Output readback differs")
        print(f"{args.version}: verified {len(data)} files -> {args.out}")
    except (OSError, KeyError, ValueError) as e:
        parser.exit(1, f"Error: {e}\n")

if __name__ == "__main__":
    main()
