# Hooks

Claude Code runs hooks automatically at fixed points in a session. tagore registers 2 hooks:

- [The Stop hook](#the-stop-hook) stays off until you enable it. Once on, it checks each turn where Claude edited a doc and asks a fresh subagent to read the updated text as a newcomer.
- [The reminder hook](#the-reminder-hook) fires on every message you send and reminds Claude of 7 `straight-talk` rules while that output style is active. It stays active whenever the plugin is enabled.

## The Stop hook

When enabled, the Stop hook executes `skills/fair-copy/scripts/fresh_eyes.py` whenever Claude tries to finish a turn (everything since your last message). If the turn edited prose in a doc, the hook requires a newcomer read by a subagent that never saw an earlier draft. It requires `python3`, plus `git` for repositories.

1. **Change discovery:** the hook scans `.md` and `.html` files modified during the turn. Inside git repositories (the starting directory and any repo one level below it), it checks commits made during the turn, uncommitted edits and new files; outside git, it checks files saved during the turn up to 4 directories deep.
2. **Visible prose only:** code blocks, inline code, HTML tags, scripts, styles and HTML comments are stripped before counting changes.
3. **Exclusions:** changelogs, generated pages, `CLAUDE.md`, `.claude/` contents and other agent-facing files are ignored ([Files that the Stop hook skips](skipped-files.md) has the complete list).
4. **Blocking condition:** the hook blocks once if at least 20 characters of prose changed across those files and Claude has not yet sent a subagent prompt containing `FRESH-EYES READ` since the last edit. It writes a packet file under `/tmp/fresh-eyes/` holding each changed Markdown section whole (or visible text within 25 lines of each HTML edit) and returns the verbatim prompt for Claude to send.
5. **Newcomer read:** Claude dispatches that prompt to a subagent on Sonnet 5.5 (unless you named another model, such as "do the newcomer read on Opus"). Reading only the packet, the subagent lists phrases a newcomer would stumble on or infer differently, and Claude fixes each point or explains why it stands.

Blocking happens at most once per turn: if Claude tries to end the turn again without running the read, or if the hook encounters an error, the turn finishes normally.

You can also build a full-file packet manually from a clone of [tagore](https://github.com/rajnandan1/tagore) with `python3 skills/fair-copy/scripts/fresh_eyes.py packet <file>`. It applies the same [skip list](skipped-files.md), names any file it omitted, and prints the packet path alongside the subagent prompt.

### Turn the Stop hook on

The Stop hook stays silent and writes nothing until `FRESH_EYES` is set to `"1"`. For every project, add an `env` block to `~/.claude/settings.json` (or add `"FRESH_EYES": "1"` to an existing `env` block):

```json
{
  "env": {
    "FRESH_EYES": "1"
  }
}
```

Use `.claude/settings.local.json` for a single personal project, or commit the same key to `.claude/settings.json` to enable it for everyone on a repo. Claude Code forwards `env` values to hooks as soon as you save the file; set the value to `"0"` to switch it back off.

While active, every hook run appends one JSON line to `~/.claude/fresh-eyes-log.jsonl` so you can confirm that the hook fired after a turn.

## The reminder hook

Claude reads [`straight-talk`](straight-talk.md) at session start and can drift over a long conversation. Alongside Claude Code's built-in active-style notice (observed on Claude Code 2.1.330), the reminder hook injects a single line naming 7 rules:

```
straight-talk is on: model what the user knows and will infer, remind them of earlier terms, less is more, answer first, keep numbers and conditions exact, define each new term, and finish with one next action.
```

Each time you send a message, `styles/straight-talk/scripts/style_reminder.py` (requiring `python3`) prints that line into Claude's context (hidden from your chat view) only when `outputStyle` resolves to `tagore:straight-talk`. It checks 3 settings files in order and stops at the first one that defines `outputStyle`:

1. `.claude/settings.local.json` in the project
2. `.claude/settings.json` in the project
3. `~/.claude/settings.json` (or `settings.json` inside `CLAUDE_CONFIG_DIR` when set)

Three cases sit outside what those files show: an organization policy, another plugin setting a global style, or a `--settings` CLI flag. In those situations the hook may print the reminder when another style is active or stay quiet when `straight-talk` is on. Any read or parse error fails silent so your message always goes through. The hook has no separate toggle; it stays active while the plugin is enabled and stays quiet whenever `straight-talk` is off outside those 3 cases.
