# How it works

Tagore works with three kinds of text in Claude Code and Codex.

- A **reply** is text the assistant writes to you inside the session, such as an answer, a question or a status update at the end of a turn.
- A **doc** is prose meant for readers outside the session, such as a PR description, a commit message, a README, a blog post or a Linear issue. A README draft in chat also counts as a doc.
- A **message** is text addressed to another person or another agent to send, post or hand off, such as an email, a Slack message, a thread comment, a status update or an agent delegation prompt.

## Parts and triggers

| Part | Covers | When it runs |
|---|---|---|
| [The `write-blog` skill](write-blog.md) | Blog posts | When you ask for a blog post, an outline or help with its structure |
| [The `write-tweet` skill](write-tweet.md) | Posts and threads on X | When you need an idea, a draft, a revision, saved work or an explanation of how For You ranks posts |
| [The `fair-copy` skill](fair-copy.md) | Docs | When you call it or the assistant selects it for a doc |
| [The `send-ready` skill](send-ready.md) | Messages | When you call it or the assistant selects it for a message |
| [Fresh Eyes Stop hook](hooks.md) | Changed `.md` and `.html` files | When the assistant ends a turn with [Fresh Eyes enabled](hooks.md) |
| [The `straight-talk` output style](straight-talk.md) | Replies | At session start in Codex and on every request in Claude Code, while active |
| [The reminder hook](hooks.md) | Replies | On each prompt while the style is active |

The Stop hook inspects only `.md` and `.html` files on disk, so it does not see text the assistant posts elsewhere (such as a PR description or an email draft).

The skills and the Stop hook skip files inside a `.scratch/` or `scratch/` folder anywhere in a project, even if you invoke a skill on that path. Those folders hold working notes rather than docs or messages; move a file out if you want it checked. [Files that the Stop hook skips](skipped-files.md) gives the full exclusion list.

## Docs

[`write-blog`](write-blog.md) drafts a blog post from your material. It uses `fair-copy` for the final edit.

[`write-tweet`](write-tweet.md) can start with a question, your notes or sources you choose. It checks claims and post length before it returns the draft in chat. It can [save preferences and draft history](network-and-files.md#write-tweet) on request.

[`fair-copy`](fair-copy.md) identifies the point of the draft, scans for stock phrases and asks a model to check the structure. After the rewrite, it compares names, numbers, quotes, links and words that limit certainty against the source. [Network calls and files written](network-and-files.md) explains which passages each agent sends to a model.

`fair-copy` can ask a new reader to check the result even with the hooks off. The optional [Fresh Eyes Stop hook](hooks.md) also covers changes outside the skill. When at least 20 characters of visible prose change across eligible files, the hook checks for a review request after the last edit. If it finds none, it asks for a review once.

## Messages

[`send-ready`](send-ready.md) prepares a draft for you to send. It separates what the recipient needs from the background you want to keep private. When an independent review applies, a new reader explains what the draft implies and what action they expect. The assistant revises unclear wording and tests shorter versions.

## Replies

When you enable `straight-talk`, Claude Code includes the style with every request. Codex loads it at session start. Both agents receive a reminder of 7 rules with each prompt. The style asks the assistant to put the answer first, define unfamiliar terms, keep numbers and conditions exact and close with one next action.

[Hooks](hooks.md) explains how to enable each feature.
