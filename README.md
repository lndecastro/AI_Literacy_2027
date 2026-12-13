# AI Literacy Program — 2027 Edition

FGCU AI Academy · Dendritic Institute for Human-Centered AI and Data Science · Florida Gulf Coast University

Author: Leandro de Castro, Ph.D.

A ten-module Jupyter Book that teaches learners to understand, use, direct, evaluate and responsibly work with AI systems, including generative and agentic AI.

**Live book:** https://lndecastro.github.io/AI_Literacy_2027/

## Structure

| Group | Pages |
| --- | --- |
| Start Here | `intro.md`, `getting_started.md` |
| Understanding AI | `ai_history.md`, `ai_branches.md`, `machine_learning.md`, `generative_ai.md` |
| Responsible AI | `responsible_ai.md` |
| Working with AI | `prompt_engineering.md`, `agentic_ai.md`, `context_engineering.md` |
| Applying AI | `foundation_models_tools.md`, `case_studies.md` |
| Resources | `landscape_snapshot.md` |

All pages are in `book/`. Module order is set in `book/_toc.yml`.

**First-time setup on GitHub:** see `GITHUB_SETUP.md`.

## Build locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter-book build book --all -W -n --keep-going   # same strict build as the GitHub Action
```

Open `book/_build/html/index.html` in a browser.

## Publish

Every push to `main` builds the book and publishes it to GitHub Pages through `.github/workflows/deploy.yml`. Pushes to other branches and pull requests build the book and attach a downloadable preview, without publishing. See `CONTRIBUTING.md` for editing rules.

## Maintenance scripts

- `scripts/build_archives.py` regenerates the downloadable ZIP files from `book/data/cases/` and `book/data/context_exercise/`.
- `scripts/draw_figures.py` redraws the timeline, learning-strategies and context-engineering figures.

## License and data

Case-study data in `book/data/cases/` is synthetic and created for teaching. Third-party documents in `book/data/` (GAO and WHO reports, the Microsoft financial sample) remain the property of their publishers and are included for educational use.
