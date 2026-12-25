# Network calls and files written

## Which text leaves your machine

The hooks run locally and make no network requests. The assistant uses your configured model provider for subagent reviews. Fresh Eyes gives the reader changed Markdown sections or excerpts of HTML text. For new files it can include the whole doc. `send-ready` gives the reader the draft and background the recipient already knows.

- In Codex, `fair-copy` runs `prose_review.py --emit-prompt`. The script prints a prompt for Codex and ignores API keys. Codex can send those passages to its configured provider.
- In Claude Code, `prose_review.py` sends [selected passages](fair-copy.md) to Google Gemini (`gemini-3.6-flash`) if you set `GEMINI_API_KEY`. Otherwise, it uses the Anthropic API (`claude-sonnet-5-5`) if you set `ANTHROPIC_API_KEY`. With neither key, it prints the prompt for Claude.
- In either agent, the optional `prose_rank.py` script downloads `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face and scores sentences locally. It needs `pip install torch transformers`.

## Fresh Eyes packets and logs

The [Stop hook](hooks.md) reads the local transcript to find the current turn and any request for a fresh reader. It writes nothing while off.

When the hook requests a review, it saves the text for the reader in a Markdown file called a packet. The packet can contain private drafts. Tagore leaves it on disk after the review. Each run of the active Stop hook also adds the time, folder and result to a log. The log does not include the draft.

| Agent | Packet folder | Log |
|---|---|---|
| Codex | `~/.codex/tagore/packets/` | `~/.codex/tagore/fresh-eyes-log.jsonl` |
| Claude Code | `/tmp/fresh-eyes/` | `~/.claude/fresh-eyes-log.jsonl` |

If you set `CODEX_HOME`, Codex uses that folder in place of `~/.codex`. The manual `fresh_eyes.py packet` command uses `/tmp/fresh-eyes/` in both agents. The manual command and both Stop hooks use `FRESH_EYES_OUT` if you set it to a different packet folder. Both hooks also accept `FRESH_EYES_LOG` for the log path.

The `straight-talk` hooks write nothing.
