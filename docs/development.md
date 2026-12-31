# Development

This reference covers repository layout, tests and the local docs build for anyone modifying [tagore](https://github.com/rajnandan1/tagore).

## Layout

Codex and Claude Code share the skills and the text of the reply style. Each agent has its own plugin manifest and marketplace file. A manifest tells the agent which parts to load. A marketplace file tells it where to find the plugin.

```
plugin.json                             the Codex manifest
.agents/plugins/marketplace.json         the Codex marketplace
codex/hooks.json                         the three Codex hook commands
codex/hook.py                            the Codex settings and turn checks
tests/test_codex.py                      the Codex tests
tests/test_write_tweet.py                the tests for draft history and preferences
.claude-plugin/plugin.json               the Claude Code manifest
.claude-plugin/marketplace.json          the Claude Code marketplace
skills/fair-copy/SKILL.md                the fair-copy skill
skills/fair-copy/hooks/                  the Claude Code Stop hook config
skills/fair-copy/scripts/                the scripts that fair-copy and the Stop hook run
skills/fair-copy/references/             the pattern list and the notes that fair-copy reads
skills/fair-copy/tests/                  the tests of fair-copy
skills/send-ready/SKILL.md               the send-ready skill
skills/write-blog/SKILL.md               the write-blog skill
skills/write-tweet/SKILL.md              the write-tweet skill
skills/write-tweet/references/ideas.md   the interview and optional bookmark review
skills/write-tweet/references/history.md the rules for saved drafts and revisions
skills/write-tweet/references/preferences.md  the rules for writing preferences
skills/write-tweet/references/ranking.md the evidence from X's For You code
skills/write-tweet/scripts/              the local history and preferences helpers
styles/straight-talk/straight-talk.md    the output style
styles/straight-talk/hooks/              the Claude Code reminder hook config
styles/straight-talk/scripts/            the reminder hook
styles/straight-talk/tests/              the test of the reminder hook
docs/                                    the pages of this site
mkdocs.yml                               the config of this site
overrides/main.html                      the link preview tags of this site
.github/workflows/docs.yml               the workflow that publishes this site
evidence/                                the writing samples and scores behind skills/fair-copy/references/models/
```

Both agents discover skills in `skills/<name>/SKILL.md`. Put Claude Code hook files in the matching `hooks/` folder and styles in `styles/<name>/`. Register them in `.claude-plugin/plugin.json` under `"hooks"` and `"outputStyles"`. The latter accepts a path or an array of paths. Codex reads `codex/hooks.json` through the `com.openai` extension in `plugin.json`. Both Stop hooks use `skills/fair-copy/scripts/fresh_eyes.py` to select text for review.

For each release, update `version` in `plugin.json`, `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. The Codex marketplace file has no version field.

## Tests

From the repository root, use `uvx` to test both agents. If you have pytest installed, replace `uvx pytest` with `python3 -m pytest`.

```sh
uvx pytest tests skills/fair-copy/tests styles/straight-talk/tests
```

The Codex tests use temporary folders with sample transcripts. They require Git and make no model calls. To check plugin discovery with the Codex CLI, run these commands from the repository root in a separate shell.

```sh
export CODEX_HOME="$(mktemp -d)"
codex plugin marketplace add "$PWD"
codex plugin add tagore@tagore
codex plugin list
```

The list must include `tagore@tagore`. Close the shell to return to your usual Codex settings. The temporary folder stays on disk.

## This site

The docs site builds from `docs/` using MkDocs with the Material theme (`mkdocs.yml`), run via `uvx`.

Preview locally while editing (prints the local URL):

```
uvx --with mkdocs-material==9.8.2 mkdocs serve
```

Build into `_site/` and fail on broken internal links:

```
uvx --with mkdocs-material==9.8.2 mkdocs build --strict
```

`docs/logo` is a symbolic link to `assets/logo/` so the README and the website share one copy of the brand assets.

`docs/credit.md` contains a single snippet include pointing to the marker comments around the Credit section in `README.md`, so credit edits happen in `README.md` alone. `docs/examples.md` pulls its captured run logs from `evidence/examples/` the same way.

Every page loads the Google Analytics script configured for rajnandan.com (`extra_javascript` in `mkdocs.yml` and settings in `docs/javascripts/analytics.js`).

Pushing to `main` triggers `.github/workflows/docs.yml` to rebuild and deploy to GitHub Pages whenever `docs/`, `assets/logo/`, `mkdocs.yml`, `README.md`, `evidence/examples/` or the workflow file changes.

Material for MkDocs reaches end of life on May 5, 2027. Its successor, Zensical, reads the same `mkdocs.yml`, though Zensical 0.1.3 does not yet follow the `docs/logo` symlink when copying assets.
