#!/usr/bin/env python3
"""Static intake of an APK / APK set / XAPK: hashes, signer, manifest, DEX, libs, engine, hosts.

usage: python3 -I apk_intake.py FILE... [--expect-cert-sha1 HEX]
Needs apksigner and aapt2 on PATH. Prints JSON. Never executes the app.
Exit 1 if a signature does not verify or does not match the expected certificate.
"""
import argparse, collections, hashlib, json, re, struct, subprocess, sys, tempfile, zipfile
from pathlib import Path

ENGINES = {"libgdx.so": "libGDX", "libunity.so": "Unity", "libil2cpp.so": "Unity IL2CPP",
           "libcocos2dcpp.so": "Cocos2d-x", "libflutter.so": "Flutter", "libgodot_android.so": "Godot"}
URL = re.compile(rb"(?:https?|wss?)://([A-Za-z0-9][A-Za-z0-9.-]+\.[A-Za-z]{2,})")
TYPE = re.compile(rb"L((?:com|org|io|net)/[A-Za-z0-9_]+(?:/[A-Za-z0-9_]+)?)/")


def run(*cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    return p.returncode, p.stdout + p.stderr


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def dex_counts(data):
    u32 = lambda off: struct.unpack_from("<I", data, off)[0]
    return {"strings": u32(56), "types": u32(64), "methods": u32(88), "classes": u32(96)}


def inspect(apk, hosts, prefixes):
    r = {"file": apk.name, "sha256": sha256(apk), "bytes": apk.stat().st_size}
    rc, out = run("apksigner", "verify", "--print-certs", "--verbose", str(apk))
    r["signature_verified"] = rc == 0
    r["cert_sha1"] = sorted(set(re.findall(r"^(?!Source Stamp).*certificate SHA-1 digest: ([0-9a-f]+)", out, re.M)))
    r["cert_sha256"] = sorted(set(re.findall(r"^(?!Source Stamp).*certificate SHA-256 digest: ([0-9a-f]+)", out, re.M)))
    r["source_stamp_sha256"] = re.findall(r"^Source Stamp Signer certificate SHA-256 digest: ([0-9a-f]+)", out, re.M)
    r["schemes"] = re.findall(r"Verified using (v[\d.]+) scheme[^:]*: true", out)
    _, badging = run("aapt2", "dump", "badging", str(apk))
    m = re.search(r"package: name='([^']*)' versionCode='([^']*)' versionName='([^']*)'", badging)
    r["package"], r["version_code"], r["version_name"] = m.groups() if m else (None, None, None)
    r["sdk"] = dict(re.findall(r"^(sdkVersion|minSdkVersion|targetSdkVersion):'(\d+)'", badging, re.M))
    r["permissions"] = sorted(set(re.findall(r"uses-permission: name='([^']+)'", badging)))
    _, tree = run("aapt2", "dump", "xmltree", "--file", "AndroidManifest.xml", str(apk))
    comps, kind = collections.defaultdict(list), None
    for line in tree.splitlines():
        e = re.match(r"\s*E: ([\w-]+)", line)
        if e:
            kind = e[1] if e[1] in ("activity", "service", "receiver", "provider") else None
            continue
        n = re.search(r'android:name\([^)]*\)="([^"]*)"', line)
        if n and kind:
            comps[kind].append(n[1])
            kind = None
    r["components"] = comps
    with zipfile.ZipFile(apk) as z:
        names = z.namelist()
        r["dex"], r["native_libs"] = {}, []
        for n in names:
            if re.fullmatch(r"classes\d*\.dex", n):
                data = z.read(n)
                r["dex"][n] = dex_counts(data)
                prefixes.update(p.decode() for p in TYPE.findall(data))
            elif n.startswith("lib/") and n.endswith(".so"):
                data = z.read(n)
                r["native_libs"].append({"path": n, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
            elif n.startswith("assets/"):
                data = z.read(n)
            else:
                continue
            hosts.update(h.decode().lower() for h in URL.findall(data))
        assets = [n for n in names if n.startswith("assets/")]
        r["assets"] = {"count": len(assets),
                       "top_dirs": collections.Counter(n.split("/")[1] for n in assets).most_common(30),
                       "extensions": collections.Counter(Path(n).suffix.lower() for n in assets).most_common(20)}
    r["engine_markers"] = sorted({ENGINES[Path(l["path"]).name] for l in r["native_libs"] if Path(l["path"]).name in ENGINES})
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--expect-cert-sha1", help="colons and case ignored")
    a = ap.parse_args()
    expect = a.expect_cert_sha1 and a.expect_cert_sha1.replace(":", "").lower()
    hosts, prefixes, inputs, apks = set(), set(), [], []
    with tempfile.TemporaryDirectory() as tmp:
        for f in a.files:
            inputs.append({"file": f.name, "sha256": sha256(f), "bytes": f.stat().st_size})
            if f.suffix.lower() == ".apk":
                apks.append(f)
                continue
            with zipfile.ZipFile(f) as z:  # XAPK / APKS / APKM
                for n in z.namelist():
                    if n.lower().endswith(".apk"):
                        dest = Path(tmp) / f"{len(apks)}-{Path(n).name}"  # basename only: no zip-slip
                        dest.write_bytes(z.read(n))
                        apks.append(dest)
        results = [inspect(p, hosts, prefixes) for p in apks]
    ok = bool(results) and all(
        r["signature_verified"] and (not expect or r["cert_sha1"] == [expect]) for r in results)
    json.dump({"inputs": inputs, "signature_ok": ok, "expected_cert_sha1": expect, "apks": results,
               "url_hosts": sorted(hosts), "class_prefixes": sorted(prefixes)}, sys.stdout, indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
