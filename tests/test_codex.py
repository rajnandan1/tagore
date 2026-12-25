"""Exercise the commands Codex runs with a private home and invented transcripts."""

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "codex" / "hook.py"


def test_plugin_paths_and_versions():
    marketplace = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    entry, = marketplace["plugins"]
    assert entry["name"] == marketplace["name"] == "tagore"
    assert entry["source"] == {"source": "local", "path": "./"}
    manifest = json.loads((ROOT / "plugin.json").read_text())
    claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    assert manifest["name"] == claude["name"] == "tagore"
    catalog = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert manifest["version"] == claude["version"] == catalog["plugins"][0]["version"]
    path = manifest["extensions"]["com.openai"]["hooks"]
    hooks = json.loads((ROOT / path).read_text())["hooks"]
    assert set(hooks) == {"SessionStart", "UserPromptSubmit", "Stop"}
    for groups in hooks.values():
        group, = groups
        hook, = group["hooks"]
        assert hook["command"] == 'python3 -I -B "${PLUGIN_ROOT}/codex/hook.py"'
    assert all("codex" not in name for name in claude["hooks"])


def test_skill_paths_and_reviewers():
    copy = (ROOT / "skills/fair-copy/SKILL.md").read_text()
    send = (ROOT / "skills/send-ready/SKILL.md").read_text()
    assert "/mnt/skills/" not in copy and "~/.codex/" not in copy
    assert "SKILL.md" in copy and "--emit-prompt" in copy
    assert "$tagore:fair-copy" in send
    for text in (copy, send):
        assert "Codex" in text and "fork_turns" in text


def stamp(t):
    return datetime.fromtimestamp(t, timezone.utc).isoformat().replace("+00:00", "Z")


def row(t, kind, **payload):
    return json.dumps({"timestamp": stamp(t), "type": kind, "payload": payload})


def invoke(tmp_path, event="Stop", *, settings=None, extra=None, **data):
    home = tmp_path / "home"
    config = tmp_path / "custom codex"
    config.mkdir(exist_ok=True)
    project = tmp_path / "project"
    project.mkdir(exist_ok=True)
    if settings is not None:
        (config / "tagore.json").write_text(json.dumps(settings))
    env = {"HOME": str(home), "CODEX_HOME": str(config), "PATH": os.environ["PATH"], **(extra or {})}
    payload = {"cwd": str(project), "hook_event_name": event, "turn_id": "current",
               "transcript_path": str(tmp_path / "session.jsonl"), **data}
    result = subprocess.run([sys.executable, "-I", "-B", str(RUN)], cwd=project, env=env,
                            input=json.dumps(payload), capture_output=True, text=True, check=True)
    assert result.stderr == ""
    return json.loads(result.stdout) if result.stdout else None


def test_default_off_and_separate_from_claude(tmp_path):
    settings = tmp_path / "home/.claude/settings.json"
    settings.parent.mkdir(parents=True)
    settings.write_text('{"outputStyle":"tagore:straight-talk"}')
    for event in ("SessionStart", "UserPromptSubmit", "Stop"):
        assert invoke(tmp_path, event) is None
    assert not list((tmp_path / "custom codex").iterdir())
    assert list(settings.parent.iterdir()) == [settings]


def test_style_on_start_and_reminder_on_prompt(tmp_path):
    style = (ROOT / "styles/straight-talk/straight-talk.md").read_text().split("---\n", 2)[2].strip()
    start = invoke(tmp_path, "SessionStart", settings={"straight-talk": True})
    assert start == {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": style}}
    reminder = invoke(tmp_path, "UserPromptSubmit", prompt="private text")["hookSpecificOutput"]
    assert reminder["hookEventName"] == "UserPromptSubmit"
    assert reminder["additionalContext"].startswith("straight-talk is on:")
    assert "private text" not in str(reminder) and len(reminder["additionalContext"]) < 300
    assert invoke(tmp_path, "Stop") is None
    assert invoke(tmp_path, "SessionStart", extra={"TAGORE_STRAIGHT_TALK": "0"}) is None


def sample(tmp_path):
    now = time.time()
    project = tmp_path / "project"
    project.mkdir()
    doc = project / "Quick start.md"
    doc.write_text("Turn the handle clockwise until the two blue dots touch.")
    os.utime(doc, (now, now))
    transcript = tmp_path / "session.jsonl"
    transcript.write_text("\n".join([
        row(now - 60, "event_msg", type="task_started", turn_id="old"),
        row(now - 5, "event_msg", type="task_started", turn_id="current"),
        row(now - 4, "turn_context", turn_id="current"),
        "bad line",
    ]) + "\n")
    return transcript, doc, now


def test_stop_requests_one_read_and_ignores_old_work(tmp_path):
    transcript, doc, now = sample(tmp_path)
    previous = doc.with_name("old.md")
    previous.write_text("This unrelated draft must stay out of the packet.")
    os.utime(previous, (now - 6, now - 6))
    out = invoke(tmp_path, settings={"fresh-eyes": True})
    assert out["decision"] == "block" and "FRESH-EYES READ" in out["reason"]
    assert "sonnet" not in out["reason"].lower() and "fork_turns" in out["reason"]
    assert 'task_name="fresh_eyes"' in out["reason"]
    folder = tmp_path / "custom codex/tagore"
    packet, = (folder / "packets").glob("*.md")
    assert str(packet) in out["reason"]
    assert "blue dots" in packet.read_text() and "unrelated" not in packet.read_text()
    assert invoke(tmp_path, stop_hook_active=True) is None
    assert invoke(tmp_path, extra={"FRESH_EYES": "0"}) is None
    assert len(list((folder / "packets").glob("*.md"))) == 1
    log = (folder / "fresh-eyes-log.jsonl").read_text()
    assert [json.loads(r)["result"] for r in log.splitlines()] == ["blocked", "continuation"]
    assert "blue dots" not in log
    assert not (tmp_path / "home/.claude").exists()


@pytest.mark.parametrize("name,args,delta,block", [
    ("spawn_agent", {"message": "FRESH-EYES READ. Check the packet.", "fork_turns": "none"}, 1, False),
    ("spawn_agent", {"message": "FRESH-EYES READ."}, -1, True),
    ("spawn_agent", {"message": "FRESH-EYES READ.", "fork_turns": "all"}, 1, True),
    ("spawn_agent", {"message": "Another task."}, 1, True),
    ("spawn_agent", {"message": "opaque", "task_name": "fresh_eyes", "fork_turns": "none"}, 1, False),
    ("spawn_agent", {"message": "opaque", "task_name": "fresh_eyes_2", "fork_turns": "none"}, 1, False),
    ("spawn_agent", {"message": "opaque", "task_name": "fresh_eyes", "fork_turns": "all"}, 1, True),
    ("spawn_agent", {"message": "opaque", "task_name": "fresh_eyes", "fork_turns": "none"}, -1, True),
    ("spawn_agent", {"message": "opaque", "task_name": "fresh_eyes_test", "fork_turns": "none"}, 1, True),
    ("exec_command", {"cmd": "echo FRESH-EYES READ"}, 1, True),
])
def test_reader_after_last_edit(tmp_path, name, args, delta, block):
    transcript, _, now = sample(tmp_path)
    with transcript.open("a") as stream:
        print(row(now + delta, "response_item", type="function_call", name=name, arguments=json.dumps(args)), file=stream)
    result = invoke(tmp_path, extra={"FRESH_EYES": "1"})
    assert bool(result) == block


def test_missing_or_unrelated_transcript_never_blocks(tmp_path):
    transcript, doc, now = sample(tmp_path)
    assert invoke(tmp_path, settings={"fresh-eyes": True}, turn_id="other") is None
    assert invoke(tmp_path, transcript_path=None) is None
    transcript.write_text("not json\n")
    assert invoke(tmp_path) is None
    assert not (tmp_path / "custom codex/tagore/packets").exists()


def test_codex_git_subdirectory_and_paths_with_spaces(tmp_path):
    transcript, doc, now = sample(tmp_path)
    repo = doc.parent
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subdir = repo / "code"
    subdir.mkdir()
    (repo / "AGENTS.md").write_text("These instructions should never reach a reader.")
    target = tmp_path / "elsewhere.md"
    target.write_text("A private draft outside the repository that must stay out.")
    (repo / "link.md").symlink_to(target)
    result = invoke(tmp_path, extra={"FRESH_EYES": "1"}, cwd=str(subdir))
    assert result["decision"] == "block"
    packet, = (tmp_path / "custom codex/tagore/packets").glob("*.md")
    assert "Quick start.md" in packet.read_text()
    assert "outside" not in packet.read_text() and "instructions" not in packet.read_text()


def test_codex_no_review_for_an_unchanged_turn(tmp_path):
    transcript, doc, now = sample(tmp_path)
    os.utime(doc, (now - 6, now - 6))
    assert invoke(tmp_path, extra={"FRESH_EYES": "1"}) is None


def test_codex_style_and_invalid_settings(tmp_path):
    config = tmp_path / "custom codex"
    config.mkdir()
    (config / "tagore.json").write_text("{")
    assert invoke(tmp_path, "SessionStart") is None
    assert invoke(tmp_path, "SessionStart", extra={"TAGORE_STRAIGHT_TALK": "1"})
    assert invoke(tmp_path, "SessionStart", settings={"straight-talk": "false"}) is None


def test_packet_override_and_unique_files(tmp_path):
    sample(tmp_path)
    folder = tmp_path / "review"
    log = tmp_path / "logs/eyes.jsonl"
    env = {"FRESH_EYES": "1", "FRESH_EYES_OUT": str(folder), "FRESH_EYES_LOG": str(log)}
    for _ in range(2):
        assert invoke(tmp_path, extra=env)["decision"] == "block"
    packets = list(folder.glob("*.md"))
    assert len(packets) == 2
    assert all(p.stat().st_mode & 0o077 == 0 for p in packets)
    assert len(log.read_text().splitlines()) == 2
    assert not (tmp_path / "custom codex/tagore").exists()


def test_tracked_edit_only_includes_changed_section(tmp_path):
    transcript, doc, now = sample(tmp_path)
    repo = doc.parent
    git = ["git", "-C", str(repo)]
    subprocess.run([*git, "init", "-q"], check=True)
    initial = "# Intro\n\n## Prior topic\n\nOlder unrelated text.\n\n## Next topic\n\n"
    doc.write_text(initial + "Previous instructions.\n")
    subprocess.run([*git, "add", "--", doc.name], check=True)
    date = stamp(now - 100)
    subprocess.run([*git, "-c", "user.name=Test", "-c", "user.email=test@example.com",
                    "-c", "core.hooksPath=/dev/null", "commit", "--no-gpg-sign", "-qm", "Initial doc"],
                   env={**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}, check=True)
    doc.write_text(initial + "Turn the handle clockwise until the two blue dots touch.\n")
    assert invoke(tmp_path, settings={"fresh-eyes": True})["decision"] == "block"
    packet, = (tmp_path / "custom codex/tagore/packets").glob("*.md")
    text = packet.read_text()
    assert "blue dots" in text and "Older unrelated text" not in text
