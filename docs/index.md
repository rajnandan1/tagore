# ![tagore](logo/tagore-wordmark.svg#only-light){ width="240" } ![tagore](logo/tagore-wordmark-dark.svg#only-dark){ width="240" }

tagore is a Claude Code plugin for writing that other people (or other agents) actually have to read. It bundles 4 parts:

- **[The `fair-copy` skill](fair-copy.md)** strips out sentence patterns that read as model-written (such as "it's not X, it's Y", conclusion-style headers and aphoristic closers) and verifies that the rewrite kept every fact the reader needs.
- **[The `send-ready` skill](send-ready.md)** prepares outbound messages to another person or agent by modeling what they know, need, should not know and will infer, keeping private context out by default, testing with a brand-new subagent on each round and trimming filler until further cuts would hurt clarity or naturalness.
- **[A Stop hook](hooks.md#the-stop-hook)** (off until you [enable it](hooks.md#turn-the-stop-hook-on)) intercepts turns that changed a doc and requires a fresh subagent to read the updated text as a newcomer.
- **[The `straight-talk` output style](straight-talk.md)** shapes Claude's in-session replies so they model what you know and might infer, lead with the answer, keep numbers exact, define new terms and end on one next action.

`fair-copy`, its scripts and the Stop hook come from Oskar Austegard's declauding skill (see [Credit](credit.md)); `send-ready` and `straight-talk` are tagore's own.

## Install

Run these 2 commands inside Claude Code:

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

Start with [Quick start](quick-start.md) to try all 4 parts once, or read [How it works](how-it-works.md) to see which part handles which text.
