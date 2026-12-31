# Ideas and draft history

The writer can save one idea or draft, resume it in another chat, and see earlier versions. Codex and Claude Code share one local history per computer user. The file is `~/.local/share/tagore/write-tweet.sqlite3`. It contains unencrypted text.

## When to use it

- By default, keep the work in chat. “Save this draft” saves that draft once. It leaves the automatic history setting unchanged.
- For “Keep my draft history”, set `history` to `on` in [preferences](preferences.md). Explain what the skill will save and where. For “Stop keeping history”, set it to `off`. This preserves existing entries.
- With history on, check recent entries for idea requests. Offer to resume unfinished work. For a completed topic, suggest a different example, objection or question. Save a chosen idea if work stops there. Save the draft the user sees and its later revisions under the same ID. Omit rejected ideas and trial versions.
- Skip automatic reads and writes for another author or an opt-out such as “Keep this one out of history.” Keep private sources, bookmarks, interview transcripts and sensitive details out of history. Use entries only as writing material. Recheck claims before reuse.
- If the request could refer to several entries, offer short previews and ask which one. If it names one entry, proceed. For a review, check the requested period, separate unfinished work from completed posts and suggest a next step. Distinguish a recent sample from the full history. Missing history proves nothing about activity on X.

## Record what happened

Use `idea` for a one-sentence idea, `draft` for the actual copy and `done` when the writer says it is final. Use `published` only when the writer confirms publication or you check the exact live post at their request. A status change never posts to X. For a new post based on a published one, start a separate draft.

For a thread, save all posts together with blank lines between them. An optional `note` can record a structure the writer wants to reuse, a correction or a question to resolve. Record performance only with a source, metric and time window. Never infer a cause from counts.

## Use the helper

Resolve `scripts/history.py` from this skill's folder. Use its full path. Pass JSON through standard input with a quoted delimiter. For example, to save a new idea and receive its ID, run

```sh
python3 -I "/path/to/write-tweet/scripts/history.py" save <<'JSON'
{"status":"idea","text":"Compare the day a fix is ready with the day it ships.","note":"Ask for the two dates."}
JSON
```

Pass the same ID after `save` for each revision. Send just the changed fields. For example, after the writer approves a draft, send `{"status":"done"}`. Editing the text of a completed entry returns it to `draft` unless you explicitly supply a status. Use an empty string to remove a stale note from the new revision. Earlier revisions stay available.

| Command after the script path | Result |
| --- | --- |
| `list` | Ten most recently changed items with previews and UTC dates. Use `--status draft` or `--limit 30` to change the selection. |
| `get ID` | All revisions of one item, newest last |
| `forget ID` | Removes that item and its revisions |
| `clear` | Removes all history entries and keeps preferences |

Use `forget` or `clear` only on explicit request. Clearing history leaves automatic history unchanged. Neither command erases chat transcripts. Check the result before reporting success. If a tool fails, say what you could not read or save and continue in chat.
