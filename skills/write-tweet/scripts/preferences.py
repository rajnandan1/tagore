"""Manage the local write-tweet preferences shared by Codex and Claude Code."""

import argparse
import json
import sys
import tempfile
from pathlib import Path

FILE = Path.home() / ".config" / "tagore" / "write-tweet.json"
FIELDS = {"reader", "goal", "topics", "voice", "formats", "avoid", "history"}


def preferences(stream, *, patch=False):
    data = json.load(stream)
    if not isinstance(data, dict) or data.keys() - FIELDS:
        raise ValueError("Expected a JSON object with fields from " + ", ".join(sorted(FIELDS)))
    for key, value in data.items():
        if patch and value is None:
            continue
        if not isinstance(value, str) or not value.strip() or len(value) > 500:
            raise ValueError(f"{key} must be a short, nonempty string (up to 500 characters)")
        if key == "history" and value not in ("on", "off"):
            raise ValueError("history must be on or off")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("show", "update", "clear"))
    action = parser.parse_args().action
    if action == "clear":
        FILE.unlink(missing_ok=True)
        return

    try:
        with FILE.open(encoding="utf-8") as stream:
            current = preferences(stream)
    except FileNotFoundError:
        current = {}
    if action == "show":
        print(json.dumps(current, ensure_ascii=False))
        return

    for key, value in preferences(sys.stdin, patch=True).items():
        if value is None:
            current.pop(key, None)
        else:
            current[key] = value
    if not current:
        FILE.unlink(missing_ok=True)
        return

    FILE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    stream = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=FILE.parent, delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            json.dump(current, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temp.replace(FILE)
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"write-tweet preferences: {error}")
