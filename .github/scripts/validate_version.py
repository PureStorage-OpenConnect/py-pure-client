#!/usr/bin/env python3
"""Decide whether the version in pyproject.toml needs a GitHub Release.

pyproject.toml is the source of truth. Results for the workflow:
  - GITHUB_ENV:    VERSION=<version>
  - GITHUB_OUTPUT: release=true   version is new, create the release
                   release=false  version is already released, nothing to do
Exits 1 when the version is invalid or lower than the latest release.
"""

import json
import os
import subprocess
import sys
import tomllib
from typing import NoReturn


def parse_version(v):
    """Parses a Semantic Versioning string into a tuple of integers."""
    parts = v.split(".")
    if len(parts) == 3 and all(p.isdigit() for p in parts):
        return tuple(int(p) for p in parts)
    return None


def fail(message) -> NoReturn:
    print(f"::error::{message}")
    sys.exit(1)


def read_pyproject_version():
    try:
        with open("pyproject.toml", "rb") as f:
            version = tomllib.load(f).get("project", {}).get("version")
    except Exception as e:
        fail(f"Failed to read pyproject.toml: {e}")
    if not version:
        fail("No project.version in pyproject.toml")
    return version


def fetch_release_tags():
    try:
        result = subprocess.run(
            ["gh", "release", "list", "--limit", "10", "--json", "tagName"],
            capture_output=True,
            text=True,
            check=True,
        )
        return [r.get("tagName", "") for r in json.loads(result.stdout)]
    except Exception as e:
        fail(f"Failed to fetch releases from GitHub via gh CLI: {e}")


def write_result(version, release):
    """Passes the version and the decision to the next workflow steps."""
    with open(os.environ["GITHUB_ENV"], "a") as f:
        f.write(f"VERSION={version}\n")
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"release={'true' if release else 'false'}\n")


def main():
    # 1. Version comes from the tree, not from a PR title or commit message
    version = read_pyproject_version()
    current = parse_version(version)
    if not current:
        fail(f"Invalid version format: {version}")

    # 2. Compare with existing GitHub Releases
    tags = fetch_release_tags()

    # Already released: a push that did not bump the version, or a re-run
    if version in tags:
        print(f"Version {version} is already released. Nothing to do.")
        write_result(version, release=False)
        return

    released = [(parsed, t) for t in tags if (parsed := parse_version(t))]
    if released:
        highest, tag = max(released)
        if current < highest:
            fail(f"Version {version} is lower than latest release {tag}")
        print(f"Version {version} is new. Latest release is {tag}.")
    else:
        print(f"Version {version} is new. No previous releases found.")

    write_result(version, release=True)


if __name__ == "__main__":
    main()
