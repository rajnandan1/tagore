"""Keep a local revision history for the writer's own ideas and posts."""

import argparse
import json
import os
import sqlite3
import sys
from pathlib import Path
from uuid import uuid4

FILE = Path.home() / ".local" / "share" / "tagore" / "write-tweet.sqlite3"
STATES = ("idea", "draft", "done", "published")


def save(db, item):
    changes = json.load(sys.stdin)
    if not isinstance(changes, dict) or not changes or changes.keys() - {"status", "text", "note"}:
        raise ValueError("Supply status, text or note as JSON")
    db.execute("BEGIN IMMEDIATE")
    old = None
    if item is not None:
        old = db.execute(
            "SELECT status, text, note FROM history WHERE item=? ORDER BY revision DESC LIMIT 1",
            (item,),
        ).fetchone()
        if not old:
            raise ValueError("Unknown history ID")
    entry = dict(old) if old else {"note": ""}
    entry.update(changes)
    if entry.get("status") not in STATES:
        raise ValueError("Expected status: " + ", ".join(STATES))
    if not isinstance(entry.get("text"), str) or not entry["text"].strip():
        raise ValueError("Expected nonempty text")
    if not isinstance(entry["note"], str):
        raise ValueError("Expected a text note")
    if old and entry["text"] != old["text"] and old["status"] in ("done", "published"):
        if "status" not in changes:
            entry["status"] = "draft"
    item = item or uuid4().hex[:12]
    if not old or entry != dict(old):
        db.execute(
            "INSERT INTO history (item, status, text, note) VALUES (?, ?, ?, ?)",
            (item, entry["status"], entry["text"], entry["note"]),
        )
    return {"item": item, "status": entry["status"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    recent = actions.add_parser("list")
    recent.add_argument("--status", choices=STATES)
    recent.add_argument("--limit", type=int, default=10)
    actions.add_parser("get").add_argument("item")
    actions.add_parser("save").add_argument("item", nargs="?")
    actions.add_parser("forget").add_argument("item")
    actions.add_parser("clear")
    args = parser.parse_args()

    if not FILE.exists() and args.action != "save":
        return [] if args.action in ("list", "get") else {"revisions_removed": 0}
    os.umask(0o077)
    FILE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(FILE) as db:
        db.row_factory = sqlite3.Row
        db.execute("""
            CREATE TABLE IF NOT EXISTS history (
                revision INTEGER PRIMARY KEY, item TEXT, updated_utc TEXT DEFAULT CURRENT_TIMESTAMP,
                status TEXT, text TEXT, note TEXT)
        """)
        if args.action == "save":
            return save(db, args.item)
        if args.action == "forget":
            deleted = db.execute("DELETE FROM history WHERE item=?", (args.item,))
            return {"revisions_removed": deleted.rowcount}
        if args.action == "clear":
            return {"revisions_removed": db.execute("DELETE FROM history").rowcount}
        if args.action == "get":
            rows = db.execute("SELECT * FROM history WHERE item=? ORDER BY revision", (args.item,))
        else:
            rows = db.execute(
                """
                SELECT item, updated_utc, status, substr(text, 1, 120) AS preview
                FROM history WHERE revision IN (SELECT max(revision) FROM history GROUP BY item)
                AND (? IS NULL OR status = ?) ORDER BY revision DESC LIMIT ?
                """,
                (args.status, args.status, args.limit),
            )
        return [dict(row) for row in rows]


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False))
    except (OSError, ValueError, sqlite3.Error) as error:
        sys.exit(f"write-tweet history: {error}")
