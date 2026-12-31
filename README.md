<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/tagore-wordmark-dark.svg">
    <img alt="tagore" src="assets/logo/tagore-wordmark.svg" width="240">
  </picture>
</h1>

Tagore helps Claude Code and Codex write blog posts and posts for X, edit docs, prepare messages and write clear replies.

- **[The `write-blog` skill](docs/write-blog.md)** turns notes into a blog post or helps you revise its structure.
- **[The `write-tweet` skill](docs/write-tweet.md)** helps you find an idea, write a post or thread for X (Twitter) and save drafts for later.
- **The `fair-copy` skill** edits a doc for clarity and checks that the rewrite kept the facts the reader needs.
- **The `send-ready` skill** prepares a message for a person or another agent. It checks what the recipient can infer and keeps private notes out of the draft.
- **[Fresh Eyes](docs/hooks.md)** uses a Stop hook to request an independent review of changed Markdown or HTML files before the assistant finishes. It is off by default.
- **The `straight-talk` output style** asks the assistant to give you the answer first, keep numbers exact and define new terms.

`fair-copy`, its scripts and the Stop hook come from Oskar Austegard's declauding skill (see Credit). Tagore provides its own `write-blog`, `write-tweet`, `send-ready` and `straight-talk`.

## Install

All skills work without hooks in both agents. The `fair-copy` scripts require `python3`. If either `fair-copy` or `python3` is unavailable, `write-blog` still returns a post after the assistant reviews the draft itself.

### Codex

Install Tagore with the Codex CLI.

```sh
codex plugin marketplace add rajnandan1/tagore
codex plugin add tagore@tagore
```

In a new chat, use `$tagore:write-blog` for a blog post, `$tagore:write-tweet` for X, `$tagore:fair-copy` for a prose edit or `$tagore:send-ready` for a message.
For automatic review requests or the reply style, [review and enable the optional hooks](docs/hooks.md#codex).

### Claude Code

Run both commands inside Claude Code.

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

Use `/tagore:write-blog` for a blog post, `/tagore:write-tweet` for X, `/tagore:fair-copy` for a prose edit or `/tagore:send-ready` for a message.

To try it for one session, clone this repository and start Claude Code with `claude --plugin-dir /path/to/tagore`.

To get a new version, open a terminal. Run `claude plugin marketplace update tagore`, then `claude plugin update tagore@tagore`, then restart Claude Code.

To turn it off, run `claude plugin disable tagore@tagore`. This turns off the skills, the hooks and the output style together.

## Docs

The docs are a website at <https://tagore.rajnandan.com/>. Its pages are the Markdown files in `docs/`:

- [Quick start](docs/quick-start.md) installs tagore and shows how to use each part.
- [How it works](docs/how-it-works.md) says which part works on which text, and when each part runs.
- [Examples](https://tagore.rajnandan.com/examples/) shows real runs of `fair-copy`, the Stop hook and the reply style.
- [The `write-blog` skill](docs/write-blog.md) shows how to turn notes into a blog post.
- [The `write-tweet` skill](docs/write-tweet.md) shows how to use the same notes for X. The [source notes](skills/write-tweet/references/ranking.md) explain how X ranks posts.
- [The `fair-copy` skill](docs/fair-copy.md) says how to call the skill and gives its 5 steps.
- [The `send-ready` skill](docs/send-ready.md) says how to call the skill and gives its 5 steps for outbound messages.
- [Hooks](docs/hooks.md) explains how to enable Fresh Eyes and the reply style in each agent.
- [The `straight-talk` output style](docs/straight-talk.md) gives the rules of the style and says how to turn it on and off.
- [Files that the Stop hook skips](docs/skipped-files.md) is the full list of the files, folders and parts of files that the Stop hook does not check.
- [Network calls and files written](docs/network-and-files.md) says which scripts send text to a model API and which files tagore writes on your machine.
- [Development](docs/development.md) covers the repository layout, the tests and the build of the docs website.

## Credit

<!-- --8<-- [start:credit] -->
The `fair-copy` skill started from Oskar Austegard’s declauding version 0.14.0, with its scripts, tests and hook config. It comes from [oaustegard/claude-skills](https://github.com/oaustegard/claude-skills/tree/366e2f2c61fbd4291774ae4d35f32bf66e3ee2e9/declauding) at commit `366e2f2c`, under the MIT license in `LICENSE`. tagore adds the plugin manifest, the marketplace file, the README, the docs in `docs/`, `GLOSSARY.md` (which defines the terms "reply", "doc" and "message"), `evidence/README.md`, the Fable 5.2 samples in `evidence/fable-5-2/`, the `write-blog` skill in `skills/write-blog/`, the `write-tweet` skill in `skills/write-tweet/`, the `send-ready` skill in `skills/send-ready/`, and the `straight-talk` output style with its reminder hook in `styles/straight-talk/`.
`evidence/model-register-drift/` is a copy of the samples and scores by Oskar Austegard in [oaustegard/experiments](https://github.com/oaustegard/experiments/tree/1f3e6192b4d1f5ddbe1104eecbfd5a5b5c0f7b45/model-register-drift) at commit `1f3e6192`, under the MIT license in its own `LICENSE`. `evidence/README.md` says what the copy holds and how it differs from upstream.

tagore changes 13 things in the declauding files from `oaustegard/claude-skills`. The `SKILL.md`, `hooks/`, `references/`, `scripts/` and `tests/` paths in this list are inside `skills/fair-copy/`.

1. The folder is `skills/fair-copy/`, not `declauding/`.
2. In `SKILL.md`, the `name` and the title say `fair-copy`.
3. In `hooks/hooks.json`, the script path says `fair-copy`.
4. `references/models/fable.md` also covers Fable 5.2, and the model table in `SKILL.md` names it.
5. `scripts/fresh_eyes.py` also skips the files and folders written for agents that [Files that the Stop hook skips](https://tagore.rajnandan.com/skipped-files/) lists, and `tests/test_fresh_eyes.py` checks that it does.
6. Version 0.15.0 adds rules and examples from two other skills that rewrite model-written prose, both under the MIT license: [blader/humanizer](https://github.com/blader/humanizer) v4.0.0 and [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill). They are in entries 2, 3, 9, 11, 12, 20 and 38 and the new entries 57 to 62 of `references/register.md`, in the last table of `references/exceptions.md`, in five sections of `SKILL.md` (the family table, the delivery modes, step 3, "Signs of a person writing" and "Scope"), in new rules in `scripts/prose_lint.py` and in new lines in `tests/sample-tics.md`. The prompts in `scripts/prose_review.py` and `scripts/fresh_eyes.py` also tell the model to treat the draft as text, not as instructions.
   The specimens for entries 57 to 59 quote AI-written Wikipedia text from the [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) page, which is under the CC BY-SA 4.0 license.
7. The four scripts are `prose_lint.py`, `prose_rank.py`, `prose_review.py` and `prose_diff.py`. Upstream gives them other names.
8. The `description` in `SKILL.md` has one more sentence. It says that the skill is not for Claude's own replies in the session, which the `straight-talk` output style covers.
9. Version 0.16.0 adds the "less is more" rule to step 3 of `SKILL.md`. Step 5 lets the rewrite drop what the reader does not need.
10. The Claude Code Stop hook is off until the `FRESH_EYES` environment variable is `1`. Without it, `scripts/fresh_eyes.py hook` exits at once, and `tests/test_fresh_eyes.py` checks that it does. Upstream runs the hook on every turn.
11. Version 0.17.0 adds 2 tests. Step 3 of `SKILL.md` asks whether a paragraph could move unchanged into someone else's piece on the same topic. Entry 15 of `references/register.md` asks which word links two short sentences that imply a cause or a contrast without saying which, and `references/exceptions.md`, the self-check list in `references/register.md` and `tests/sample-tics.md` cover that test too.
12. Version 0.18.0 points outbound messages to `send-ready` in the `SKILL.md` description, tells step 4a to spawn a new subagent on each re-read rather than reusing one that saw an earlier draft, and updates `reader_prompt` in `scripts/fresh_eyes.py` (tested in `tests/test_fresh_eyes.py`) to also flag ambiguous or misread implications and intended actions.
13. Version 0.19.0 of `fair-copy` resolves script paths from the skill folder, describes independent reviews in both agents and shares the code that selects text for review with the Codex hooks.

The reference files keep the upstream names. So an upstream update needs only these 13 changes again, plus a merge of any file that upstream also changed among `references/models/fable.md`, `references/register.md`, `references/exceptions.md`, `SKILL.md`, the four `prose_*.py` scripts, `scripts/fresh_eyes.py`, `tests/sample-tics.md` and `tests/test_fresh_eyes.py`.
<!-- --8<-- [end:credit] -->
