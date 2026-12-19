# Development

This reference covers repository layout, tests and the local docs build for anyone modifying [tagore](https://github.com/rajnandan1/tagore).

## Layout

Every skill lives in its own folder under `skills/` alongside any hooks it owns, and output styles follow the same convention under `styles/`. `.claude-plugin/plugin.json` registers each hook file in `"hooks"` and the output style path in `"outputStyles"`.

```
.claude-plugin/plugin.json               the plugin manifest
.claude-plugin/marketplace.json          the catalog that /plugin marketplace add reads
skills/fair-copy/SKILL.md                the fair-copy skill
skills/fair-copy/hooks/                  the Stop hook config
skills/fair-copy/scripts/                the scripts that fair-copy and the Stop hook run
skills/fair-copy/references/             the pattern list and the notes that fair-copy reads
skills/fair-copy/tests/                  the tests of fair-copy
skills/send-ready/SKILL.md               the send-ready skill
styles/straight-talk/straight-talk.md    the output style
styles/straight-talk/hooks/              the reminder hook config
styles/straight-talk/scripts/            the reminder hook
styles/straight-talk/tests/              the test of the reminder hook
docs/                                    the pages of this site
mkdocs.yml                               the config of this site
overrides/main.html                      the link preview tags of this site
.github/workflows/docs.yml               the workflow that publishes this site
evidence/                                the writing samples and scores behind skills/fair-copy/references/models/
```

Extending the plugin follows three conventions: new skills go in `skills/<name>/SKILL.md` (with any hook config under `hooks/` registered in `plugin.json`'s `"hooks"` array), new output styles go under `styles/<name>/` and are referenced in `"outputStyles"` (which accepts one path or an array), and every release bumps `version` in both `plugin.json` and `marketplace.json`.

## Tests

From the repository root, run `uvx pytest skills/fair-copy/tests styles/straight-talk/tests` (or `python3 -m pytest` with the same paths if pytest is installed).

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
