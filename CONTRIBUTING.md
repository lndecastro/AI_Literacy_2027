# Editing guide — AI Literacy 2027 Edition

Rules that keep the book consistent and cheap to maintain. Read before editing.

## Files and order

- Pages live in `book/`. Filenames are descriptive and carry **no module numbers** (`agentic_ai.md`, not `Module_7_...md`).
- Module order is set in `book/_toc.yml`. To renumber, change `_toc.yml` and the `# Module N:` title lines. Links written as `` {ref}`module-agents` `` (with no link text) update automatically, because they display the target's title. Explicit numbers elsewhere do **not** update and must be changed by hand: the module tables and the framework alignment table in `intro.md`, the concept ownership table below, the learning-journey figure (`images/AILiteracyJourney2027.png`), link texts that contain a number, and any video script that names a module number.
- Images go in `book/images/`; downloadable files in `book/data/`.
- New modules start from `templates/module_template.md`.

## Cross-references

- Every module starts with a label, e.g. `(module-agents)=`. Key sections have labels too, e.g. `(context-workspaces)=`, `(responsible-use-checklist)=`.
- Refer to other pages with `{ref}` links, never with typed numbers. Prefer the form without link text, ``{ref}`module-agents` ``, which displays the module's current title. Avoid ``{ref}`Module 7 <module-agents>` ``, which hard-codes the number.
- Section headings are not hand-numbered. Video parts use `## Part I — Title`.

Current module labels: `module-history`, `module-branches`, `module-learning`, `module-genai`, `module-ethics`, `module-prompting`, `module-agents`, `module-context`, `module-tools`, `module-cases`; plus `getting-started`, `landscape-snapshot`, `responsible-use-checklist`, `responsible-use-checklist-intro`, `agent-loop`, `autonomy-scale`, `task-brief`, `reverse-prompting`, `meta-prompting`, `context-workspaces`, `case-agentic`, `capstone`.

## Content rules

- **Durable content in modules; volatile content in the Landscape Snapshot.** Product names, versions, menus, prices and legal deadlines go in `landscape_snapshot.md` only. Modules name tools only as examples of a category.
- **Concept ownership.** Each concept is taught in full in one module and referenced elsewhere:

| Concept | Primary module |
| --- | --- |
| Context windows | 4 Generative AI |
| Ethics, accountability, privacy | 5 Responsible AI |
| Prompt anatomy and techniques; reverse and meta-prompting | 6 Prompt Engineering |
| Agents, autonomy, delegation, tools, MCP, skills, prompt injection | 7 Agentic AI |
| Memory, RAG, personalized instructions, assistants, workspaces | 8 Context Engineering |
| Model and platform selection | 9 Foundation Models and Tools |

- **Depth layers.** Main text = Core. 🛠 activities = Applied. `Going deeper` dropdowns = optional.
- **Responsible-use checklist.** The exact six questions appear in `responsible_ai.md` and `intro.md` only. Other pages link to them.
- **Every activity needs an accessible path** that does not require a paid subscription.
- **Every activity is labeled** directly under its heading with its status and estimated time, e.g. `*Required · about 40 minutes*`. Status is **Required**, **Recommended** or **Optional**. The 15–20 hour program estimate covers Required activities only; update it if Required activities change.
- **Landscape Snapshot dates.** Change a section's *last checked* date only after every entry in that section has been checked against current official sources.
- **Videos follow frozen text.** Do not change a module's text after its freeze without updating the video script.
- Update the `*Last reviewed:*` line whenever a page is reviewed.
- Author name: **Leandro de Castro**; in author fields, **Leandro de Castro, Ph.D.** (`_config.yml`, `README.md`, `intro.md`). No other form.

## Before merging to `main`

1. The GitHub Action build must pass (it treats warnings as errors).
2. Check new external links open.
3. Add a line to the change log in `intro.md` (and in the Snapshot if it changed).

## Downloadable archives and figures

- The ZIP files in `book/data/` are generated from their folders. After changing any file in `book/data/cases/` or `book/data/context_exercise/`, run `python scripts/build_archives.py` from the repository root and commit the regenerated ZIPs with the source changes.
- The timelines, learning-strategies and context-engineering figures are drawn by `scripts/draw_figures.py` (requires `cairocffi` and the Inter font). Edit the text there and re-run it, rather than editing the PNGs.
- Check every new or changed figure in the rendered book in light and dark themes and on a phone-sized screen. Give informative figures descriptive alternative text that states their content and relationships, not only their title.

## Facilitator materials

Answer keys and facilitator notes are **not** stored in this public repository. Keep them in Canvas or a private repository.
