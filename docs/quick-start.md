# Quick start

This walkthrough covers Claude Code and Codex. The hooks and `fair-copy` scripts require `python3`. The Stop hook also uses `git` inside Git repositories.

## 1. Install the plugin

### Codex

Install Tagore with the Codex CLI.

```sh
codex plugin marketplace add rajnandan1/tagore
codex plugin add tagore@tagore
```

In a new chat, use `$tagore:write-blog` for a blog post, `$tagore:write-tweet` for X, `$tagore:fair-copy` for a prose edit or `$tagore:send-ready` for a message.
All skills work without hooks. For automatic review requests or the reply style, [review and enable the optional hooks](hooks.md#codex).

### Claude Code

Run both commands inside Claude Code.

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

For a one-session trial without installing, clone [tagore](https://github.com/rajnandan1/tagore) and launch Claude Code with `claude --plugin-dir /path/to/tagore`.

## 2. Draft a blog post with `write-blog`

Start with `$tagore:write-blog` in Codex or `/tagore:write-blog` in Claude Code. In the same message, paste the request from [the pottery class example](write-blog.md#pottery-class-example). Both agents return a title and a draft in chat.

### Write a post for X

Use `$tagore:write-tweet` in Codex or `/tagore:write-tweet` in Claude Code. The command alone starts a [short interview](write-tweet.md#start-without-a-topic). If you have the pottery notes in chat, try “Turn the pottery teacher's notes into one post for X.” [Compare two possible openings](write-tweet.md#pottery-class-example).

## 3. Rewrite a draft with `fair-copy`

In Codex, try `$tagore:fair-copy Tighten this draft and keep the numbers.` Include the draft with the request in either agent.

In Claude Code, try `/tagore:fair-copy Tighten this draft and keep the numbers.`

Both agents return a rewrite in chat for pasted text. If you give a file path, the assistant edits the file in place and summarizes the changes. See [the five steps](fair-copy.md).

## 4. Prepare an outbound message with `send-ready`

In Codex, try `$tagore:send-ready Check this message before I send it.` In either agent, include the recipient, context and any draft.

In Claude Code, try `/tagore:send-ready Check this message before I send it.`

Both agents return a draft for you to send. The [skill guide](send-ready.md) explains what stays private and how many reviews to expect.

## 5. Enable the Stop hook for changed docs

In Codex, [enable Fresh Eyes](hooks.md#codex) and ask Codex to edit a README. A change of at least 20 characters of visible prose can trigger a review.

In Claude Code, the Stop hook stays off by default. Enable it globally by adding `"FRESH_EYES": "1"` inside the `env` block of `~/.claude/settings.json`:

```json
{
  "env": {
    "FRESH_EYES": "1"
  }
}
```

Ask Claude to edit at least 20 characters of prose in a Markdown or HTML file.

In both agents, the hook can request a review once per turn. A review request does not guarantee a completed review. Check the [log](network-and-files.md) for `"result": "blocked"`. This means the hook requested a review. [Hooks](hooks.md) lists which files count and when the hook stays quiet.

## 6. Enable the `straight-talk` output style

In Codex, [enable straight-talk](hooks.md#codex) and start a new chat.

In Claude Code, select the style with this command.

```
/output-style tagore:straight-talk
```

In either agent, try "What is a Git branch, and how do I create one?" Look for a definition first and a command at the end. In Claude Code, use `/output-style default` to return to the default style.

[The `straight-talk` output style](straight-talk.md) covers all rules and global setup.

## Update or disable tagore

To update the Codex installation from step 1, run `codex plugin marketplace upgrade tagore`, then `codex plugin add tagore@tagore`. Check the installed version with `codex plugin list`.

In the Codex CLI, open `/plugins` and select Tagore to disable it. To keep the skills and disable only the hooks, change [the two settings](hooks.md#codex) in `tagore.json`.

In Claude Code, pull a newer release with `claude plugin marketplace update tagore`, then `claude plugin update tagore@tagore`, then restart Claude Code.

In Claude Code, disable the skills, hooks and output style together with `claude plugin disable tagore@tagore`.
