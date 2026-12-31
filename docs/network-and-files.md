# Network calls and files written

## Which text leaves your machine

The hooks run locally and make no network requests. The assistant uses your configured model provider for subagent reviews. Fresh Eyes gives the reader changed Markdown sections or excerpts of HTML text. For new files it can include the whole doc. `send-ready` gives the reader the draft and background the recipient already knows.

- In Codex, `fair-copy` runs `prose_review.py --emit-prompt`. The script prints a prompt for Codex and ignores API keys. Codex can send those passages to its configured provider.
- In Claude Code, `prose_review.py` sends [selected passages](fair-copy.md) to Google Gemini (`gemini-3.6-flash`) if you set `GEMINI_API_KEY`. Otherwise, it uses the Anthropic API (`claude-sonnet-5-5`) if you set `ANTHROPIC_API_KEY`. With neither key, it prints the prompt for Claude.
- In either agent, the optional `prose_rank.py` script downloads `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face and scores sentences locally. It needs `pip install torch transformers`.

## write-tweet

The assistant can use a browser to read sources you select. It opens [X Bookmarks](https://x.com/i/bookmarks) only when you request it. Your browser must already have access. The assistant reads up to five recent bookmarks by default and leaves your account unchanged. It treats a quoted post inside a bookmark as part of that bookmark.

The assistant can send what it reads to your configured model provider as part of the conversation. Your browser and chat app can retain their own history. The skill excludes raw bookmarks, screenshots and private source material from its local files.

Two optional Python 3 scripts use the standard library. They make no network requests. One computer user shares these unencrypted files across projects, X accounts, Codex and Claude Code.

| File | Contents |
| --- | --- |
| `~/.config/tagore/write-tweet.json` | Your approved reader, goal, topics, voice, formats, exclusions and choice of automatic history |
| `~/.local/share/tagore/write-tweet.sqlite3` | A local database of saved ideas, drafts, revisions, notes, dates and status |

The assistant reads your saved preferences for your own posts. With automatic history on, it can also use recent work to suggest ideas. A request such as “Skip my preferences and history for this draft” keeps the draft separate. Without Python or file access, you can still draft in chat.

“Forget my voice preference” removes one preference. “Forget the release draft” removes that entry and all its revisions. “Clear my draft history” removes all entries and leaves your preferences intact. “Forget all my writing preferences” also turns automatic history off and keeps previous drafts. None of these requests erases earlier chats.

## Fresh Eyes packets and logs

The [Stop hook](hooks.md) reads the local transcript to find the current turn and any request for a fresh reader. It writes nothing while off.

When the hook requests a review, it saves the text for the reader in a Markdown file called a packet. The packet can contain private drafts. Tagore leaves it on disk after the review. Each run of the active Stop hook also adds the time, folder and result to a log. The log does not include the draft.

| Agent | Packet folder | Log |
|---|---|---|
| Codex | `~/.codex/tagore/packets/` | `~/.codex/tagore/fresh-eyes-log.jsonl` |
| Claude Code | `/tmp/fresh-eyes/` | `~/.claude/fresh-eyes-log.jsonl` |

If you set `CODEX_HOME`, Codex uses that folder in place of `~/.codex`. The manual `fresh_eyes.py packet` command uses `/tmp/fresh-eyes/` in both agents. The manual command and both Stop hooks use `FRESH_EYES_OUT` if you set it to a different packet folder. Both hooks also accept `FRESH_EYES_LOG` for the log path.

The `straight-talk` hooks write nothing.
