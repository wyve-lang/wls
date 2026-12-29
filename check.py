#!/usr/bin/env python3
"""Holds the examples of the specification against a compiler.

    WYVEC=path/to/wyvec python3 check.py

An example is a block that begins with ```wyve. What may stand after that:
    body            it belongs inside of `int main(void)`
    reject="text"   the compiler refuses it, and the error has this text
    stops           it compiles, and one of its checks stops the program
A block without these compiles. If a block ```output comes right after it, it is run and has to print that."""
import concurrent.futures as cf
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WYVEC = os.environ.get("WYVEC", "wyvec")
BLOCK = re.compile(r"^```wyve([^\n]*)\n(.*?)^```$(?:\n+^```output\n(.*?)^```$)?", re.M | re.S)


def examples(path):
    text = path.read_text()
    for m in BLOCK.finditer(text):
        info = dict(re.findall(r'(\w+)(?:="([^"]*)")?', m[1]))
        yield f"{path.relative_to(HERE)}:{text[:m.start()].count(chr(10)) + 1}", info, m[2], m[3]


def held(example):
    where, info, code, prints = example
    if unknown := set(info) - {"body", "reject", "stops"}:
        return f"{where}: what is {', '.join(sorted(unknown))}?"
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "a.wyv"
        f.write_text(f"int main(void) {{\n{code}return 0;\n}}\n" if "body" in info else code)
        run = "stops" in info or prints is not None
        r = subprocess.run([WYVEC, "run" if run else "check", f], capture_output=True, text=True, timeout=60)
    said = f"\n{(r.stdout + r.stderr).strip()}\n"
    if "reject" in info:
        return None if r.returncode == 1 and info["reject"] in r.stderr + r.stdout else f"{where}: should be refused with: {info['reject']}{said}"
    if "stops" in info:
        return None if "stopped by one of its run-time checks" in r.stderr else f"{where}: should stop{said}"
    if r.returncode != 0:
        return f"{where}: should be taken{said}"
    return None if prints is None or r.stdout == prints else f"{where}: should print\n{prints}and prints{said}"


def main():
    if not shutil.which(WYVEC):
        sys.exit(f"there is no `{WYVEC}`: set WYVEC")
    all_ = [e for f in sorted((HERE / "spec").glob("*.md")) for e in examples(f)]
    with cf.ThreadPoolExecutor(3) as pool:
        wrong = [w for w in pool.map(held, all_) if w]
    print("\n".join(wrong + [f"{len(all_) - len(wrong)} of {len(all_)} examples are as the text says"]))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
