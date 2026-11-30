#!/usr/bin/env python3
"""Check that every download in a Scoop manifest matches its SHA-256."""

import hashlib
import json
import sys
import urllib.request


def sha256_of(url):
    with urllib.request.urlopen(url) as response:
        return hashlib.sha256(response.read()).hexdigest()


def check(manifest_path):
    """Return True only if every architecture's download matches its hash."""
    with open(manifest_path) as f:
        manifest = json.load(f)
    ok = True
    for arch, entry in manifest["architecture"].items():
        actual = sha256_of(entry["url"])
        if actual != entry["hash"]:
            print(f"{arch}: hash mismatch, got {actual}")
            ok = False
    return ok


if __name__ == "__main__":
    sys.exit(0 if check(sys.argv[1]) else 1)
