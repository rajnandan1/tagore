# ![tagore](logo/tagore-wordmark.svg#only-light){ width="240" } ![tagore](logo/tagore-wordmark-dark.svg#only-dark){ width="240" }

Tagore helps Claude Code and Codex write blog posts and posts for X, edit docs, prepare messages and write clear replies.

- **[The `write-blog` skill](write-blog.md)** turns notes into a blog post or helps you revise its structure.
- **[The `write-tweet` skill](write-tweet.md)** helps you find an idea, write a post or thread for X (Twitter) and save drafts for later.
- **[The `fair-copy` skill](fair-copy.md)** edits a doc for clarity and checks that the rewrite kept the facts the reader needs.
- **[The `send-ready` skill](send-ready.md)** prepares a message for a person or another agent. It checks what the recipient can infer and keeps private notes out of the draft.
- **[Fresh Eyes](hooks.md)** uses a Stop hook to request an independent review of changed Markdown or HTML files before the assistant finishes. It is off by default.
- **[The `straight-talk` output style](straight-talk.md)** asks the assistant to give you the answer first, keep numbers exact and define new terms.

`fair-copy`, its scripts and the Stop hook come from Oskar Austegard's declauding skill (see [Credit](credit.md)). Tagore provides its own `write-blog`, `write-tweet`, `send-ready` and `straight-talk`.

## Install

All skills work without hooks in both agents. The `fair-copy` scripts require `python3`. If either `fair-copy` or `python3` is unavailable, `write-blog` still returns a post after the assistant reviews the draft itself.

### Codex

Install Tagore with the Codex CLI.

```sh
codex plugin marketplace add rajnandan1/tagore
codex plugin add tagore@tagore
```

In a new chat, use `$tagore:write-blog` for a blog post, `$tagore:write-tweet` for X, `$tagore:fair-copy` for a prose edit or `$tagore:send-ready` for a message.
For automatic review requests or the reply style, [review and enable the optional hooks](hooks.md#codex).

### Claude Code

Run these 2 commands inside Claude Code:

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

Use `/tagore:write-blog` for a blog post, `/tagore:write-tweet` for X, `/tagore:fair-copy` for a prose edit or `/tagore:send-ready` for a message.

Start with [Quick start](quick-start.md) to try each part, or read [How it works](how-it-works.md) to see which part handles which text.
