"""Exercise write-tweet across separate runs in a temporary home."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/write-tweet/scripts"


def run(home, action, data=None, *, check=True, script="preferences.py", args=()):
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPTS / script), action, *args],
        env={**os.environ, "HOME": str(home)},
        cwd=home,
        capture_output=True,
        text=True,
        input=json.dumps(data),
        check=check,
    )


def test_preferences(tmp_path):
    file = tmp_path / ".config/tagore/write-tweet.json"
    assert json.loads(run(tmp_path, "show").stdout) == {}
    assert not file.parent.exists()
    run(tmp_path, "update", {"reader": "Teachers", "voice": "Short sentences"})
    run(tmp_path, "update", {"voice": "Café chatter", "avoid": "Hashtags"})
    assert json.loads(run(tmp_path, "show").stdout) == {
        "reader": "Teachers", "voice": "Café chatter", "avoid": "Hashtags",
    }
    if os.name == "posix":
        assert file.stat().st_mode & 0o077 == 0
    run(tmp_path, "update", {"voice": None})
    assert json.loads(run(tmp_path, "show").stdout) == {"reader": "Teachers", "avoid": "Hashtags"}
    run(tmp_path, "clear")
    assert not file.exists()


@pytest.mark.parametrize("invalid", [{"bookmarks": ["post"]}, {"voice": 3}, {"goal": " "}, {"history": "yes"}, []])
def test_invalid_update_preserves_preferences(tmp_path, invalid):
    run(tmp_path, "update", {"topics": "Design"})
    assert run(tmp_path, "update", invalid, check=False).returncode != 0
    assert json.loads(run(tmp_path, "show").stdout) == {"topics": "Design"}


def test_unreadable_preferences_are_not_replaced(tmp_path):
    file = tmp_path / ".config/tagore/write-tweet.json"
    file.parent.mkdir(parents=True)
    file.write_text('{"voice":')
    assert run(tmp_path, "update", {"reader": "Designers"}, check=False).returncode != 0
    assert file.read_text() == '{"voice":'


def history(home, *args, data=None):
    result = run(home, args[0], data, script="history.py", args=args[1:])
    return json.loads(result.stdout)


def test_history_across_sessions(tmp_path):
    file = tmp_path / ".local/share/tagore/write-tweet.sqlite3"
    assert history(tmp_path, "list") == []
    assert history(tmp_path, "clear") == {"revisions_removed": 0}
    assert not file.parent.exists()
    run(tmp_path, "update", {"history": "on"})
    idea = {"status": "idea", "text": "Shipping speed", "note": "Check the dates"}
    item = history(tmp_path, "save", data=idea)["item"]
    if os.name == "posix":
        assert file.stat().st_mode & 0o077 == 0
    draft = {"status": "draft", "text": "The fix was ready Tuesday.\nWe ship Fridays."}
    history(tmp_path, "save", item, data=draft)
    history(tmp_path, "save", item, data={"text": "We ship on Fridays. ☕"})
    for status in ("done", "done", "published"):
        history(tmp_path, "save", item, data={"status": status})
    revisions = history(tmp_path, "get", item)
    assert [r["status"] for r in revisions] == ["idea", "draft", "draft", "done", "published"]
    assert revisions[1]["text"] == draft["text"]
    assert revisions[-1]["text"] == "We ship on Fridays. ☕"
    assert revisions[-1]["note"] == idea["note"]
    assert revisions[-1]["updated_utc"]
    assert history(tmp_path, "list", "--status", "draft") == []
    assert history(tmp_path, "list")[0]["item"] == item

    other = history(tmp_path, "save", data=idea)["item"]
    assert history(tmp_path, "list", "--limit", "1")[0]["item"] == other
    run(tmp_path, "update", {"history": "off"})
    assert len(history(tmp_path, "list")) == 2
    assert history(tmp_path, "forget", item) == {"revisions_removed": 5}
    assert history(tmp_path, "get", item) == []
    assert history(tmp_path, "get", other)[0]["text"] == idea["text"]
    history(tmp_path, "clear")
    assert history(tmp_path, "list") == []
    assert json.loads(run(tmp_path, "show").stdout) == {"history": "off"}


@pytest.mark.parametrize("status", ["done", "published"])
def test_edited_copy_needs_new_approval(tmp_path, status):
    item = history(tmp_path, "save", data={"status": status, "text": "Friday"})["item"]
    history(tmp_path, "save", item, data={"note": "Check the date"})
    history(tmp_path, "save", item, data={"text": "Thursday"})
    revisions = history(tmp_path, "get", item)
    assert [r["status"] for r in revisions] == [status, status, "draft"]


def test_invalid_revision_keeps_history(tmp_path):
    item = history(tmp_path, "save", data={"status": "draft", "text": "One line"})["item"]
    for target, change in [
        ("missing", {"status": "done"}),
        (item, {"status": "posted?"}),
        (item, {"text": ""}),
        (item, {"bookmarks": []}),
        (item, {"note": 42}),
    ]:
        result = run(tmp_path, "save", change, script="history.py", args=(target,), check=False)
        assert result.returncode != 0
    run(tmp_path, "clear")
    assert len(history(tmp_path, "get", item)) == 1
    assert history(tmp_path, "list")[0]["status"] == "draft"
