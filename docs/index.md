# ![tagore](logo/tagore-wordmark.svg#only-light){ width="240" } ![tagore](logo/tagore-wordmark-dark.svg#only-dark){ width="240" }

Tagore helps Claude Code and Codex edit docs, prepare messages and write clear replies.

- **[The `fair-copy` skill](fair-copy.md)** edits a doc for clarity and checks that the rewrite kept the facts the reader needs.
- **[The `send-ready` skill](send-ready.md)** prepares a message for a person or another agent. It checks what the recipient can infer and keeps private notes out of the draft.
- **[Fresh Eyes](hooks.md)** uses a Stop hook to request an independent review of changed Markdown or HTML files before the assistant finishes. It is off by default.
- **[The `straight-talk` output style](straight-talk.md)** asks the assistant to give you the answer first, keep numbers exact and define new terms.

`fair-copy`, its scripts and the Stop hook come from Oskar Austegard's declauding skill (see [Credit](credit.md)); `send-ready` and `straight-talk` are tagore's own.

## Install

### Codex

Install Tagore with the Codex CLI.

```sh
codex plugin marketplace add rajnandan1/tagore
codex plugin add tagore@tagore
```

In a new chat, use `$tagore:fair-copy` for a doc or `$tagore:send-ready` for a message.
Both skills work without hooks. For automatic review requests or the reply style, [review and enable the optional hooks](hooks.md#codex).

### Claude Code

Run these 2 commands inside Claude Code:

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

Use `/tagore:fair-copy` for a doc or `/tagore:send-ready` for a message.

Start with [Quick start](quick-start.md) to try all 4 parts once, or read [How it works](how-it-works.md) to see which part handles which text.
