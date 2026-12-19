# Quick start

This walkthrough installs tagore and tries each of its 4 parts once in Claude Code. Both bundled hooks require `python3`, and the Stop hook also uses `git` inside git repositories.

## 1. Install the plugin

Run these 2 commands inside Claude Code:

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

For a one-session trial without installing, clone [tagore](https://github.com/rajnandan1/tagore) and launch Claude Code with `claude --plugin-dir /path/to/tagore`.

## 2. Rewrite a draft with `fair-copy`

Hand Claude a draft and ask it to "de-claude this", "humanize this" or "this reads like AI", or call `/tagore:fair-copy`. Pasted text comes back rewritten in chat; a file path is edited in place with a short change summary. See [the `fair-copy` guide](fair-copy.md) for all 5 steps.

## 3. Prepare an outbound message with `send-ready`

Share your context and ask Claude to "make this send-ready" or "check this before I send it", or call `/tagore:send-ready`. Claude models what the recipient knows and should not know, keeps private context out by default, runs fresh subagents until wording is unambiguous, and trims filler until further cuts would hurt clarity or naturalness. See [the `send-ready` guide](send-ready.md) for all 5 steps.

## 4. Enable the Stop hook for changed docs

The Stop hook stays off by default. Enable it globally by adding `"FRESH_EYES": "1"` inside the `env` block of `~/.claude/settings.json`:

```json
{
  "env": {
    "FRESH_EYES": "1"
  }
}
```

Next, have Claude write or edit at least 20 characters of prose in a `.md` or `.html` file. When Claude tries to end the turn, the hook intercepts once and requires a fresh subagent (one that never saw the previous draft) to read the updated text as a newcomer, report anything confusing or misread, and let Claude fix or explain each point. [Hooks](hooks.md#the-stop-hook) lists which files count, when it stays quiet and how to enable it per project.

## 5. Enable the `straight-talk` output style

Run:

```
/output-style tagore:straight-talk
```

Starting with your next message, Claude models what you already know and might infer, leads with the answer, keeps numbers exact, defines unfamiliar terms and closes with one next action. Switch back anytime with `/output-style default`.

[The `straight-talk` output style](straight-talk.md) covers all rules and global setup.

## Update or disable tagore

Pull a newer release with `claude plugin marketplace update tagore`, then `claude plugin update tagore@tagore`, then restart Claude Code.

Disable the skills, hooks and output style together with `claude plugin disable tagore@tagore`.
