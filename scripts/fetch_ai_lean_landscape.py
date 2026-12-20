#!/usr/bin/env python3
"""Fetch GitHub metadata and Lean statistics for the AI-math landscape.

Read-only: downloads public source archives into a temp dir and greps them.
Never writes to the inspected repositories.

Usage:
    export GH_TOKEN=<token>
    python3 fetch_ai_lean_landscape.py --out data/ai_lean_repos.json
    python3 fetch_ai_lean_landscape.py --out out.json --no-download  # metadata only
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request

REPOS = [
    "leanprover-community/mathlib4",
    "google-deepmind/formal-conjectures",
    "google-deepmind/formal-papers",
    "google-deepmind/formal-quantum-computation",
    "google-deepmind/formal-imo",
    "google-deepmind/miniF2F",
    "anthropics/formal-math",
    "trishullab/PutnamBench",
    "openai/miniF2F",
    "yangky11/miniF2F-lean4",
    "zhangir-azerbayev/ProofNet",
    "rahul3613/ProofNet-lean4",
    "lean-dojo/LeanDojo",
    "google-research/math-opt-benchmark",
]
API = "https://api.github.com"


def api_get(path, token):
    req = urllib.request.Request(
        API + path,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "User-Agent": "ai-lean-landscape",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def grep_count(root, pattern, files_only=False):
    cmd = ["grep", "-rI", "--include=*.lean", "-E", pattern, root]
    if files_only:
        cmd.insert(1, "-l")
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    return len([x for x in out.splitlines() if x.strip()])


def archive_stats(full_name, token, workdir):
    owner, name = full_name.split("/")
    tgz = os.path.join(workdir, name + ".tgz")
    url = f"https://codeload.github.com/{owner}/{name}/tar.gz/HEAD"
    try:
        urllib.request.urlretrieve(url, tgz)
        dest = os.path.join(workdir, name)
        with tarfile.open(tgz) as tf:
            members = tf.getmembers()
            root = members[0].name.split("/")[0]
            tf.extractall(workdir)
            shutil.move(os.path.join(workdir, root), dest)
    except Exception as exc:  # network / archive failure is reported, not hidden
        return {"error": str(exc)}
    lean = subprocess.run(
        ["find", dest, "-name", "*.lean"], capture_output=True, text=True
    ).stdout.splitlines()
    return {
        "lean_files": len(lean),
        "sorry_files": grep_count(dest, r"\bsorry\b", files_only=True),
        "sorry_occurrences": grep_count(dest, r"\bsorry\b"),
        "axiom_declarations": grep_count(dest, r"^[[:space:]]*axiom[[:space:]]"),
        "tree_size_mb": round(
            sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(dest) for f in fs)
            / 1e6,
            1,
        ),
        "has_lakefile": any(
            f.startswith("lakefile") for f in os.listdir(dest)
        ),
        "lean_toolchain": (
            open(os.path.join(dest, "lean-toolchain")).read().strip()
            if os.path.exists(os.path.join(dest, "lean-toolchain"))
            else None
        ),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/ai_lean_repos.json")
    ap.add_argument("--no-download", action="store_true")
    args = ap.parse_args()
    token = os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GH_TOKEN is required (environment variable only)")

    rows = []
    workdir = tempfile.mkdtemp(prefix="ai-lean-")
    try:
        for full in REPOS:
            meta = api_get("/repos/" + full, token)
            row = {
                "full_name": full,
                "stars": meta.get("stargazers_count"),
                "pushed_at": meta.get("pushed_at"),
                "archived": meta.get("archived"),
                "description": meta.get("description"),
                "default_branch": meta.get("default_branch"),
                "locally_verified": False,
                "verification_note": "no Lean toolchain in this environment",
            }
            if not args.no_download:
                row.update(archive_stats(full, token, workdir))
            rows.append(row)
            print(full, row.get("lean_files"), flush=True)
            time.sleep(0.5)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as fh:
        json.dump(
            {
                "collected_at": time.strftime("%Y-%m-%d"),
                "method": "GitHub REST API + codeload tarball + grep",
                "locally_verified": False,
                "repos": rows,
            },
            fh,
            ensure_ascii=False,
            indent=1,
        )
    print("wrote", args.out)


if __name__ == "__main__":
    main()
