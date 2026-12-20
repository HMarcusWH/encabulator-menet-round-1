#!/usr/bin/env python3
"""Offline integrity check for this repository. Standard library only; takes a few seconds.

    python3 verify_repo.py

It checks that:
  1. every relative Markdown link points to a file or folder that exists;
  2. every .json file parses, and every line of every .jsonl call log parses;
  3. every .py script compiles;
  4. each round's MANIFEST.sha256 lists exactly the round's files, and every hash matches;
  5. each round has a TIMESTAMP_UTC;
  6. the README counts agree with the archived JSON-RPC requests.

It does not re-run any mathematics. For that, see "Re-running" in README.md.
"""
import argparse
from pathlib import Path
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ROUNDS = ["round-1", "round-2", "round-3", "round-4", "round-5"]
SKIP_DIRS = {".git", ".lake", "_build", "__pycache__", "third_party"}


def repo_files():
    out = []
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in fs:
            out.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def transcript_counts(files, problems):
    # Attribute requests to the directory holding the receipt, even when
    # a later round preserves an earlier aborted run.
    counts = {r: [0, 0, 0] for r in ROUNDS}
    for path in files:
        r = path.split("/")[0]
        if not path.endswith(".jsonl"):
            continue
        abandoned = "_aborted_" in path or "/failed_first_profile_attempt/" in path
        with open(path, encoding="utf-8") as log:
            for i, line in enumerate(log, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                    if r in counts:
                        method = record["request"]["method"]
                        if not isinstance(method, str) or not method:
                            raise ValueError("missing method")
                        column = int(abandoned) if method == "tools/call" else 2
                        counts[r][column] += 1
                except (ValueError, KeyError, TypeError) as e:
                    problems.append(f"invalid JSONL {path} line {i}: {e}")
                    break
    return counts


def count_table(counts):
    rows = [(r, *values) for r, values in counts.items()]
    rows.append(("Total", *map(sum, zip(*counts.values()))))
    return "\n".join(
        f"| {r} | {regular:,} | {aborted:,} | {regular + aborted:,} | {other:,} | {regular + aborted + other:,} |"
        for r, regular, aborted, other in rows
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", type=lambda value: Path(value).resolve(), help="check the original answer key bytes")
    args = parser.parse_args()
    os.chdir(ROOT)
    files = repo_files()
    problems = []

    link = re.compile(r"\]\(([^)\s]+)\)")
    for f in files:
        if not f.endswith(".md"):
            continue
        text = open(f, encoding="utf-8").read()
        for m in link.finditer(text):
            target = m.group(1).split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), target))):
                problems.append(f"broken link in {f}: {m.group(1)}")

    counts = transcript_counts(files, problems)
    table = count_table(counts)
    print(table)
    with open("README.md", encoding="utf-8") as readme:
        if table not in readme.read():
            problems.append("README transcript counts differ from the logs")
    if args.key:
        try:
            digest = hashlib.sha256(args.key.read_bytes()).hexdigest()
        except OSError as exc:
            parser.error(str(exc))
        if digest != "1ea83266762ff09c6df82f125ec7eff18cd6c643be3da28dd3275eb694bc995c":
            problems.append("answer key differs from the pre-submission commitment")
        else:
            print("Answer key matches the SHA-256 commitment")

    n_json = n_py = 0
    for f in files:
        if f.endswith(".json"):
            n_json += 1
            try:
                json.load(open(f, encoding="utf-8"))
            except ValueError as e:
                problems.append(f"invalid JSON {f}: {e}")
        elif f.endswith(".py"):
            n_py += 1
            try:
                compile(open(f, encoding="utf-8").read(), f, "exec")
            except SyntaxError as e:
                problems.append(f"syntax error {f}: {e}")

    for r in ROUNDS:
        mpath = f"{r}/MANIFEST.sha256"
        if not os.path.exists(os.path.join(r, "TIMESTAMP_UTC")):
            problems.append(f"{r}: no TIMESTAMP_UTC")
        listed = {}
        for line in open(mpath, encoding="utf-8"):
            if line.strip():
                h, p = line.rstrip("\n").split("  ", 1)
                listed[p[2:] if p.startswith("./") else p] = h
        present = {f[len(r) + 1:] for f in files if f.startswith(r + "/") and f != mpath}
        for p in sorted(present - set(listed)):
            problems.append(f"{r}: file not in manifest: {p}")
        for p in sorted(set(listed) - present):
            problems.append(f"{r}: manifest lists missing file: {p}")
        for p, h in listed.items():
            fp = os.path.join(r, p)
            if os.path.exists(fp) and hashlib.sha256(open(fp, "rb").read()).hexdigest() != h:
                problems.append(f"{r}: hash mismatch: {p}")

    print(f"{len(files)} files; {n_json} JSON; {n_py} scripts; "
          f"{len(ROUNDS)} manifests")
    for p in problems:
        print("PROBLEM:", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
