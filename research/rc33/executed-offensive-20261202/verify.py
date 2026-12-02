#!/usr/bin/env python3
"""Verify the frozen execution package and replay its declared exact controls.

This command does not rerun the large factor or bounded-denominator censuses.
It also does not repeat every discarded cell of the full interval enumeration.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import time
import zipfile


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    home = Path(__file__).resolve().parent
    index = json.loads((home / "PACKAGE_INDEX.json").read_text())
    archive = home / "EVIDENCE.zip"
    assert sha256(archive.read_bytes()) == index["archive_sha256"]
    expected = {item["path"]: item for item in index["files"]}
    assert len(expected) == len(index["files"])
    started = time.monotonic()
    receipts = {}
    runs = []
    with tempfile.TemporaryDirectory(prefix="rc33-executed-offensive-") as temp:
        work = Path(temp)
        with zipfile.ZipFile(archive) as source:
            assert source.testzip() is None
            names = source.namelist()
            assert len(names) == len(set(names))
            assert set(names) == set(expected)
            for name in names:
                path = PurePosixPath(name)
                assert not path.is_absolute() and ".." not in path.parts
                data = source.read(name)
                assert len(data) == expected[name]["bytes"]
                assert sha256(data) == expected[name]["sha256"]
                target = work.joinpath(*path.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
        visible = 0
        for name, metadata in expected.items():
            candidate = home / name
            if candidate.is_file():
                assert sha256(candidate.read_bytes()) == metadata["sha256"]
                visible += 1
        for domain in ("binary", "ternary", "min1"):
            output = work / (domain + "_verification_receipt.json")
            command = [sys.executable, "-B", str(work / domain / "verify_export.py"),
                       "--output", str(output)]
            t = time.monotonic()
            result = subprocess.run(command, cwd=work, capture_output=True, text=True)
            if result.returncode:
                raise RuntimeError(f"{domain} failed\n{result.stdout}\n{result.stderr}")
            assert output.is_file(), f"Missing verification receipt: {domain}"
            receipts[domain] = json.loads(output.read_text())
            runs.append({"domain": domain, "command": command,
                         "exit_status": result.returncode,
                         "seconds": time.monotonic() - t})
    result = {
        "status": "PASS",
        "archive_sha256": index["archive_sha256"],
        "archive_files_verified": len(expected),
        "visible_files_matched_to_archive": visible,
        "runtime_seconds": time.monotonic() - started,
        "subcommands": runs,
        "receipts": receipts,
        "scope": [
            "All packaged source and evidence hashes checked",
            "Declared exact controls independently rerun by each export verifier",
            "All 54 final interval cores reconstructed with exact arithmetic",
            "Known binary and ternary witnesses checked against original maps"
        ],
        "not_rerun": [
            "Large binary and ternary factor censuses",
            "Full initial interval enumeration for all 54 bases",
            "All 20000 bounded-denominator base scans",
            "Canonical imported all-height base prefix through 206",
            "Canonical imported MIN5 lower-bound census"
        ],
        "global_goals": {
            "binary_uniqueness": "OPEN",
            "MIN1_exact": "OPEN",
            "MIN5_exact": "OPEN"
        }
    }
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output is not None:
        target = args.output.resolve()
        protected = [home / "EVIDENCE.zip", home / "PACKAGE_INDEX.json", Path(__file__).resolve()]
        protected.extend(home / name for name in expected if (home / name).is_file())
        if target in protected:
            raise ValueError("The receipt may not overwrite a frozen input")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
        print(json.dumps({"status": "PASS", "output": str(target),
                          "archive_files_verified": len(expected),
                          "runtime_seconds": result["runtime_seconds"]}))
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
