"""Merges the repo.json of every plugin in plugins.txt into one repo.json.

A plugin without a repo.json is skipped. If a plugin can't be read for any other
reason (network error, broken JSON), its entry from the last run is kept.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "RancourousIvory"
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "repo.json"
REQUIRED = ("Author", "Name", "InternalName", "AssemblyVersion", "DalamudApiLevel", "DownloadLinkInstall", "DownloadLinkUpdate")


def fetch(repo):
    """Returns the plugin's repo.json text, or None if it has none."""
    # The API rather than raw.githubusercontent.com, which serves old copies for a few minutes.
    request = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{repo}/contents/repo.json?ref=main",
        headers={"Accept": "application/vnd.github.raw+json", "User-Agent": "repo-json-merge"},
    )
    token = os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8-sig")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def parse(repo, text):
    entries = json.loads(text)
    if not isinstance(entries, list) or len(entries) != 1 or not isinstance(entries[0], dict):
        raise ValueError("expected a list with one plugin")
    entry = entries[0]
    missing = [key for key in REQUIRED if not entry.get(key)]
    if missing:
        raise ValueError(f"missing {', '.join(missing)}")
    if entry["InternalName"] != repo:
        raise ValueError(f"InternalName is {entry['InternalName']}")
    for key, value in entry.items():
        if key.startswith("DownloadLink") and not str(value).startswith(f"https://github.com/{OWNER}/{repo}/"):
            raise ValueError(f"{key} points outside the plugin's repository")
    return entry


def merge(repos, previous, fetch=fetch):
    merged = []
    for repo in repos:
        try:
            text = fetch(repo)
            if text is None:
                print(f"{repo}: not released yet, skipped")
                continue
            entry = parse(repo, text)
            print(f"{repo}: {entry['AssemblyVersion']}")
        except (OSError, ValueError) as error:
            entry = previous.get(repo)
            print(f"::warning::{repo}: {error}; " + ("kept the last good entry" if entry else "skipped"))
            if entry is None:
                continue
        merged.append(entry)
    return merged


def main():
    lines = (ROOT / "plugins.txt").read_text(encoding="utf-8").splitlines()
    repos = [line.strip() for line in lines if line.strip() and not line.startswith("#")]
    previous = {}
    if OUTPUT.exists():
        previous = {entry["InternalName"]: entry for entry in json.loads(OUTPUT.read_text(encoding="utf-8"))}
    merged = merge(repos, previous)
    if not merged:
        sys.exit("No plugins found; repo.json left as it was.")
    OUTPUT.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
