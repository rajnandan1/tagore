# Hooks

A hook is a command that runs at a specific point in a session. A subagent is a separate assistant that can review a draft.

- Fresh Eyes uses the [Stop hook](#the-stop-hook) to ask a new subagent to read changed docs without the chat history.
- [The reminder hook](#the-reminder-hook) fires on every message you send and reminds the assistant of 7 `straight-talk` rules while that output style is active. In Codex, the session start hook also supplies the full style.

## Codex

Both optional features are off by default, and all three skills work without them. The three Codex hooks require `python3`. Fresh Eyes also uses `git` inside Git repositories.

| Feature | Hooks to review | What you get |
|---|---|---|
| `straight-talk` | `SessionStart` and `UserPromptSubmit` | The complete style when the session starts or resumes, then a short reminder on each prompt. |
| Fresh Eyes | `Stop` | A request for a fresh reader if the turn changed a doc and no review request followed the last edit. |

1. Open `/hooks` in the Codex CLI or **Settings > Coding > Hooks** in the desktop app.
2. Review and trust the Tagore hooks for the features you want.
3. Open or create `~/.codex/tagore.json`. If you set `CODEX_HOME`, use `tagore.json` in that folder.
4. Add only the keys for the features you want. Preserve other settings.
5. Start a new chat.

For Fresh Eyes alone, use `{"fresh-eyes": true}`. For the reply style alone, use `{"straight-talk": true}`. This example enables both features.

```json
{
  "straight-talk": true,
  "fresh-eyes": true
}
```

To disable a feature, set its value to `false` or omit its key. Start a new chat to remove the style from the conversation.
You can also set `TAGORE_STRAIGHT_TALK` or `FRESH_EYES` in the environment of the Codex process. Each variable overrides its own setting. Only `1` enables the feature.

Fresh Eyes checks Markdown and HTML in the current Git repository. Outside Git, it checks the current folder and repositories immediately below it.
After [exclusions](skipped-files.md), the hook requires a change of at least 20 characters of visible prose across all files.
It checks the local transcript for a reader request after the last edit. Codex supplies the review prompt and task name automatically.
Codex uses its default subagent model unless you select another.
If the transcript is missing or the hook cannot identify the turn, it lets the turn finish.
The hook can interrupt the end of a turn once to request a review. It cannot tell if the reader approved the text.

To check a run, see [the log and review files](network-and-files.md).
If no independent reader is available, the review request asks the assistant to check the text itself and disclose that limitation.

## The Stop hook

For Codex, see [Codex](#codex). In Claude Code, the Stop hook executes `skills/fair-copy/scripts/fresh_eyes.py` whenever Claude tries to finish a turn (everything since your last message). If the turn edited prose in a doc, the hook asks a subagent that never saw an earlier draft to read the text. It requires `python3`, plus `git` for repositories.

1. **Change discovery:** the hook scans `.md` and `.html` files modified during the turn. Inside git repositories (the starting directory and any repo one level below it), it checks commits made during the turn, uncommitted edits and new files; outside git, it checks files saved during the turn up to 4 directories deep.
2. **Visible prose only:** code blocks, inline code, HTML tags, scripts, styles and HTML comments are stripped before counting changes.
3. **Exclusions:** changelogs, generated pages, `CLAUDE.md`, `.claude/` contents and other agent-facing files are ignored ([Files that the Stop hook skips](skipped-files.md) has the complete list).
4. **Blocking condition:** the hook blocks once if at least 20 characters of prose changed across those files and Claude has not yet sent a subagent prompt containing `FRESH-EYES READ` since the last edit. It writes a packet file under `/tmp/fresh-eyes/` holding each changed Markdown section whole (or visible text within 25 lines of each HTML edit) and returns the verbatim prompt for Claude to send.
5. **Newcomer read:** Claude dispatches that prompt to a subagent on Sonnet 5.5 (unless you named another model, such as "do the newcomer read on Opus"). Reading only the packet, the subagent lists phrases a newcomer would stumble on or infer differently, and Claude fixes each point or explains why it stands.

Blocking happens at most once per turn: if Claude tries to end the turn again without running the read, or if the hook encounters an error, the turn finishes normally.

You can also build a full-file packet manually from a clone of [tagore](https://github.com/rajnandan1/tagore) with `python3 skills/fair-copy/scripts/fresh_eyes.py packet <file>`. It applies the same [skip list](skipped-files.md), names any file it omitted, and prints the packet path alongside the subagent prompt. Give the printed prompt to a new subagent with no chat history.

### Turn the Stop hook on

For Codex, see [Codex](#codex). In Claude Code, the Stop hook stays silent and writes nothing until `FRESH_EYES` is set to `"1"`. To enable it for all Claude Code projects, add an `env` block to `~/.claude/settings.json` (or add `"FRESH_EYES": "1"` to an existing `env` block):

```json
{
  "env": {
    "FRESH_EYES": "1"
  }
}
```

Use `.claude/settings.local.json` for a single personal project, or commit the same key to `.claude/settings.json` to enable it for Claude Code users who have Tagore on that repo. Claude Code forwards `env` values to hooks as soon as you save the file; set the value to `"0"` to switch it back off.

While active, every hook run appends one JSON line to `~/.claude/fresh-eyes-log.jsonl` so you can confirm that the hook fired after a turn.

## The reminder hook

Claude Code includes the active [`straight-talk`](straight-talk.md) style with each request. The reminder hook adds one line with 7 rules.

```
straight-talk is on: model what the user knows and will infer, remind them of earlier terms, less is more, answer first, keep numbers and conditions exact, define each new term, and finish with one next action.
```

Each time you send a message, `styles/straight-talk/scripts/style_reminder.py` (requiring `python3`) prints that line into Claude's context (hidden from your chat view) only when `outputStyle` resolves to `tagore:straight-talk`. It checks 3 settings files in order and stops at the first one that defines `outputStyle`:

1. `.claude/settings.local.json` in the project
2. `.claude/settings.json` in the project
3. `~/.claude/settings.json` (or `settings.json` inside `CLAUDE_CONFIG_DIR` when set)

Three cases sit outside what those files show: an organization policy, another plugin setting a global style, or a `--settings` CLI flag. In those situations the hook may print the reminder when another style is active or stay quiet when `straight-talk` is on. Any read or parse error fails silent so your message always goes through. The hook has no separate toggle; it stays active while the plugin is enabled and stays quiet whenever `straight-talk` is off outside those 3 cases.
