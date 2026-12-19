# ![tagore](logo/tagore-wordmark.svg#only-light){ width="240" } ![tagore](logo/tagore-wordmark-dark.svg#only-dark){ width="240" }

tagore is a Claude Code plugin for prose that other people read. It has 4 parts:

- **[The `fair-copy` skill](fair-copy.md)** rewrites the sentence patterns that make text read as model-written. Examples are "it's not X, it's Y", headers that state a verdict, and one-line closers that sound like a moral. Then the skill checks that the rewrite kept every fact that the reader needs.
- **[The `send-ready` skill](send-ready.md)** prepares an outbound message for another person or another agent. It models the recipient's perspective, keeps private crafting context out by default, runs a fresh subagent on every review round until every detail, implication and intended action comes through clearly, and trims the message until further cuts would hurt clarity, completeness or naturalness.
- **[A Stop hook](hooks.md#the-stop-hook)** is off until you [turn it on](hooks.md#turn-the-stop-hook-on). While it is on, it runs each time Claude tries to end a turn. If the turn changed a doc, Claude must first have a fresh subagent read the new text as a newcomer.
- **[The `straight-talk` output style](straight-talk.md)** shapes what Claude says to you in the session. Claude models what you know and will infer, stops once you have the idea, puts the answer first, keeps numbers exact, defines each new term, and ends with one next action. You turn it on and off yourself.

The `fair-copy` skill, its scripts and the Stop hook come from declauding by Oskar Austegard (see [Credit](credit.md)). The `send-ready` skill and the `straight-talk` output style are tagore's own. tagore packages all of them as a plugin that you can install.

## Install

Run these 2 commands in Claude Code:

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

Then open [Quick start](quick-start.md), which uses each of the 4 parts once. To see which part works on which text, read [How it works](how-it-works.md).
