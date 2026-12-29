#!/usr/bin/env python3
"""Holds the examples of the specification against a compiler.

    WYVEC=path/to/wyvec python3 check.py

An example is a block that begins with ```wyve. What may stand after that:
    body            it belongs inside of `int main(void)`
    reject="text"   the compiler refuses it, and the error has this text
    differs="N"     the compilers do not do it yet: see issue N of wyve-lang/wyve
    stops           it compiles, and one of its checks stops the program
A block without these compiles. If a block ```output comes right after it, it is run and has to print that; if a block
```header does, each line of that is in the C header that the compiler writes for it. `// file: name` begins another file. The
first is the one that is compiled."""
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
BLOCK = re.compile(r"^```wyve([^\n]*)\n(.*?)^```$(?:\n+^```(output|header)\n(.*?)^```$)?", re.M | re.S)


def examples(path):
    text = path.read_text()
    for m in BLOCK.finditer(text):
        info = dict(re.findall(r'(\w+)(?:="([^"]*)")?', m[1]))
        yield f"{path.relative_to(HERE)}:{text[:m.start()].count(chr(10)) + 1}", info, m[2], (m[3], m[4])


def held(example):
    where, info, code, (then, prints) = example
    if unknown := set(info) - {"body", "reject", "stops", "differs"}:
        return f"{where}: what is {', '.join(sorted(unknown))}?"
    with tempfile.TemporaryDirectory() as d:
        if "body" in info:
            code = f"int main(void) {{\n{code}return 0;\n}}\n"
        parts = re.split(r"^// file: (\S+)\n", code, flags=re.M)
        files = list(zip(parts[1::2], parts[2::2])) if len(parts) > 1 else [("a.wyv", code)]
        for name, text in files:
            (Path(d) / name).parent.mkdir(parents=True, exist_ok=True)
            (Path(d) / name).write_text(text)
        how = "header" if then == "header" else "run" if "stops" in info or prints is not None else "check"
        r = subprocess.run([WYVEC, how, Path(d) / files[0][0]], capture_output=True, text=True, timeout=60)
    said = f"\n{(r.stdout + r.stderr).strip()}\n"
    if "reject" in info:
        return None if r.returncode in (1, 3) and info["reject"] in r.stderr + r.stdout else f"{where}: should be refused with: {info['reject']}{said}"
    if "stops" in info:
        return None if "stopped by one of its run-time checks" in r.stderr else f"{where}: should stop{said}"
    if r.returncode != 0:
        return f"{where}: should be taken{said}"
    if then == "header":
        missing = [l for l in prints.strip().split("\n") if l not in r.stdout.split("\n")]
        return None if not missing else f"{where}: the header should have {missing}{said}"
    return None if prints is None or r.stdout == prints else f"{where}: should print\n{prints}and prints{said}"


def settled(example):
    """The same, the other way round for what is known to differ."""
    wrong, number = held(example), example[1].get("differs")
    if number is None:
        return wrong
    return None if wrong else f"{example[0]}: this is as the text says now: take `differs` off, and close #{number}"


def main():
    if not shutil.which(WYVEC):
        sys.exit(f"there is no `{WYVEC}`: set WYVEC")
    all_ = [e for f in sorted((HERE / "spec").glob("*.md")) for e in examples(f)]
    with cf.ThreadPoolExecutor(3) as pool:
        wrong = [w for w in pool.map(settled, all_) if w]
    print("\n".join(wrong + [f"{len(all_) - len(wrong)} of {len(all_)} examples are as expected; {sum('differs' in e[1] for e in all_)} of them differ, with an issue"]))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
