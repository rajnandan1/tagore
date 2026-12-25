"""Codex events for the two optional parts of Tagore. No Claude settings are read."""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLE = ROOT / "styles/straight-talk"
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
DATA = HOME / "tagore"
sys.path.insert(0, str(STYLE / "scripts"))
sys.path.insert(0, str(ROOT / "skills/fair-copy/scripts"))

from style_reminder import REMINDER
import fresh_eyes as eyes


def enabled(setting: str, variable: str) -> bool:
    if variable in os.environ:
        return os.environ[variable] == "1"
    try:
        settings = json.loads((HOME / "tagore.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return isinstance(settings, dict) and settings.get(setting) is True


def is_reader(item: dict) -> bool:
    if item.get("type") != "function_call" or item.get("name") != "spawn_agent":
        return False
    args = item.get("arguments")
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except ValueError:
            return False
    if not isinstance(args, dict) or args.get("fork_turns") == "all" or args.get("fork_context"):
        return False
    # Codex can store the prompt as opaque data and keep the task name visible.
    if args.get("fork_turns") == "none" and re.fullmatch(r"fresh_eyes(_[0-9]+)?", str(args.get("task_name"))):
        return True
    if eyes.MARK in str(args.get("message", "")):
        return True
    return any(isinstance(part, dict) and eyes.MARK in str(part.get("text", ""))
               for part in args.get("items") or [])


def turn_times(path: str, turn_id: str) -> tuple[float | None, float | None]:
    """Keep only timestamps. A long chat can contain many earlier turns and drafts."""
    start = read = None
    with open(path, encoding="utf-8", errors="replace") as stream:
        for line in stream:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or not isinstance(row.get("payload"), dict):
                continue
            item = row["payload"]
            kind = row.get("type")
            if kind == "event_msg" and item.get("type") == "task_started":
                start = eyes.stamp(row.get("timestamp")) if item.get("turn_id") == turn_id else None
                read = None
            elif kind == "turn_context":
                if item.get("turn_id") != turn_id:
                    start = read = None
                elif start is None:
                    start = eyes.stamp(row.get("timestamp"))
            elif start is not None and kind == "response_item" and is_reader(item):
                read = eyes.stamp(row.get("timestamp")) or read
    return start, read


def stop(event: dict) -> None:
    record = {"at": datetime.now().isoformat(timespec="seconds"), "cwd": event.get("cwd")}
    try:
        if event.get("stop_hook_active"):
            record["result"] = "continuation"
            return
        if not event.get("turn_id") or not event.get("transcript_path"):
            record["result"] = "no turn"
            return
        start, read = turn_times(event["transcript_path"], event["turn_id"])
        if start is None:
            record["result"] = "no turn"
            return
        cwd = Path(event["cwd"]).resolve()
        repo = next((p for p in (cwd, *cwd.parents) if (p / ".git").exists()), None)
        if repo:
            items = eyes.changed_in_repos(start, [repo])
        else:
            items = eyes.changed_in_repos(start, eyes.repos((str(cwd),)))
            items += eyes.changed_outside_repos(start, (str(cwd),))
        reason = eyes.review_request(
            items, read, out_dir=Path(os.environ.get("FRESH_EYES_OUT") or DATA / "packets"),
            reviewer=('a new Codex subagent without chat history (when supported, set fork_turns="none" '
                      'and task_name="fresh_eyes" or a unique numbered name such as "fresh_eyes_2". '
                      'Use the default model unless the user chose one)'),
        )
        record["result"] = "blocked" if reason else "pass"
        if reason:
            print(json.dumps({"decision": "block", "reason": reason}))
    except Exception as exc:
        record["result"] = f"error: {type(exc).__name__}"
    finally:
        eyes.log_result(record, Path(os.environ.get("FRESH_EYES_LOG") or DATA / "fresh-eyes-log.jsonl"))


def main() -> None:
    event = json.load(sys.stdin)
    name = event["hook_event_name"]
    if name == "Stop":
        if enabled("fresh-eyes", "FRESH_EYES"):
            stop(event)
    elif name in ("SessionStart", "UserPromptSubmit") and enabled("straight-talk", "TAGORE_STRAIGHT_TALK"):
        text = REMINDER
        if name == "SessionStart":
            # Only Claude Code reads the output style's YAML header.
            text = (STYLE / "straight-talk.md").read_text(encoding="utf-8").split("---\n", 2)[2].strip()
        print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "additionalContext": text}}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        pass  # Malformed input or a missing style must not interrupt the session.
