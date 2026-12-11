# Editing guide — AI Literacy 2027 Edition

Rules that keep the book consistent and cheap to maintain. Read before editing.

## Files and order

- Pages live in `book/`. Filenames are descriptive and carry **no module numbers** (`agentic_ai.md`, not `Module_7_...md`).
- Module order is set **only** in `book/_toc.yml`. To renumber, change `_toc.yml` and the `# Module N:` title line. Nothing else.
- Images go in `book/images/`; downloadable files in `book/data/`.
- New modules start from `templates/module_template.md`.

## Cross-references

- Every module starts with a label, e.g. `(module-agents)=`. Key sections have labels too, e.g. `(context-workspaces)=`, `(responsible-use-checklist)=`.
- Refer to other pages with `{ref}` links, never with typed numbers: write ``{ref}`Module 7 <module-agents>` `` rather than "see Module 7, Section 7.2".
- Section headings are not hand-numbered. Video parts use `## Part I — Title`.

Current module labels: `module-history`, `module-branches`, `module-learning`, `module-genai`, `module-ethics`, `module-prompting`, `module-agents`, `module-context`, `module-tools`, `module-cases`; plus `getting-started`, `landscape-snapshot`, `responsible-use-checklist`, `responsible-use-checklist-intro`, `agent-loop`, `autonomy-scale`, `task-brief`, `reverse-prompting`, `meta-prompting`, `context-workspaces`.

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
- **Videos follow frozen text.** Do not change a module's text after its freeze without updating the video script.
- Update the `*Last reviewed:*` line whenever a page is reviewed.
- Author name: Leandro de Castro.

## Before merging to `main`

1. The GitHub Action build must pass (it treats warnings as errors).
2. Check new external links open.
3. Add a line to the change log in `intro.md` (and in the Snapshot if it changed).

## Facilitator materials

Answer keys and facilitator notes are **not** stored in this public repository. Keep them in Canvas or a private repository.
