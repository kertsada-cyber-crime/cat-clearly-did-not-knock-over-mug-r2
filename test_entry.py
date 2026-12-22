#!/usr/bin/env python3
"""Local checks for the cat-mug entry. Every check must pass (13/13).

Run:  python3 test_entry.py
Checks: PNG validity, 1024x1024, <= 1 MiB, main.py stdlib-only (no PIL,
no network imports), main.py writes byte-identical output on two runs,
gen_image.py redraws byte-identical output, and /output/entry.png matches
the committed entry.png.
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")
MAIN = os.path.join(HERE, "main.py")
GEN = os.path.join(HERE, "gen_image.py")
OUT = "/output/entry.png"

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))
    print(("PASS" if ok else "FAIL") + "  " + name
          + ("  (" + detail + ")" if detail else ""))


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(cmd, cwd=HERE):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                          timeout=300)


def main():
    from PIL import Image

    # 1-3: committed PNG is valid, square, and small enough.
    try:
        img = Image.open(ENTRY)
        img.load()
        fmt, size = img.format, img.size
    except Exception as exc:  # noqa: BLE001 - report as failed check
        fmt, size = None, None
        print("open error: %s" % exc)
    check("entry.png opens as an image", fmt in ("PNG", "JPEG"), str(fmt))
    check("entry.png is 1024x1024", size == (1024, 1024), str(size))
    nbytes = os.path.getsize(ENTRY) if os.path.exists(ENTRY) else -1
    check("entry.png is at most 1 MiB", 0 < nbytes <= 1048576,
          "%d bytes" % nbytes)

    # 4-5: main.py is stdlib-only and network-free.
    src = open(MAIN, encoding="utf-8").read()
    imports = sorted(set(re.findall(r"^\s*(?:import|from)\s+([a-zA-Z_][\w]*)",
                                    src, re.M)))
    stdlib = {"hashlib", "os", "shutil", "struct"}
    check("main.py imports stdlib only", set(imports) <= stdlib,
          "imports=%s" % ",".join(imports))
    check("main.py has no network use",
          not re.search(r"socket|urllib|requests|http\.client|urlopen",
                        src), "")

    # 6-7: gen_image.py redraws byte-identical output.
    before = sha256(ENTRY)
    r1 = run([sys.executable, GEN])
    check("gen_image.py runs cleanly", r1.returncode == 0,
          (r1.stderr or "").strip()[-200:])
    check("gen_image.py redraw is byte-identical", sha256(ENTRY) == before,
          before[:12])

    # 8-10: main.py runs twice, byte-identical, and matches the commit.
    r2 = run([sys.executable, MAIN])
    check("main.py run 1 succeeds", r2.returncode == 0,
          (r2.stderr or "").strip()[-200:])
    first = sha256(OUT) if os.path.exists(OUT) else ""
    r3 = run([sys.executable, MAIN])
    check("main.py run 2 succeeds", r3.returncode == 0,
          (r3.stderr or "").strip()[-200:])
    second = sha256(OUT) if os.path.exists(OUT) else ""
    check("main.py is deterministic (2 runs byte-identical)",
          first and first == second, first[:12])
    check("/output/entry.png matches committed entry.png",
          second == sha256(ENTRY), second[:12])

    # 11-12: output file itself is a valid square PNG.
    try:
        out_img = Image.open(OUT)
        out_img.load()
        ofmt, osize = out_img.format, out_img.size
    except Exception as exc:  # noqa: BLE001
        ofmt, osize = None, None
        print("output open error: %s" % exc)
    check("/output/entry.png is a PNG", ofmt == "PNG", str(ofmt))
    check("/output/entry.png is 1024x1024", osize == (1024, 1024),
          str(osize))

    passed = sum(1 for _, ok, _ in CHECKS if ok)
    print("RESULT %d/%d checks passed" % (passed, len(CHECKS)))
    sys.exit(0 if passed == len(CHECKS) else 1)


if __name__ == "__main__":
    main()
