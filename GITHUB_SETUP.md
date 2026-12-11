# Upload and publish the AI Literacy 2027 Edition on GitHub

These steps create a **new repository** for the 2027 Edition. The 2025 book stays online at its current address, so existing Canvas courses keep working, and the new Canvas courses link to the new book.

Time needed: about 15 minutes.

## 1. Create the repository

1. Sign in to GitHub and click **New repository** (the **+** menu, top right).
2. Repository name: `AI_Literacy_2027`
3. Visibility: **Public**. GitHub Pages is free for public repositories; a private repository needs a paid plan for Pages.
4. Do **not** add a README, .gitignore or license (the package already has them).
5. Click **Create repository**.

If you choose a different name or account, edit the `repository: url:` line in `book/_config.yml` to match.

## 2. Upload the files

Unzip `AI_Literacy_2027.zip` on your computer. You will see a folder `AI_Literacy_2027` containing `book/`, `.github/`, `README.md` and other files.

### Option A — Git on the command line (recommended)

```bash
cd AI_Literacy_2027
git init
git add .
git commit -m "AI Literacy 2027 Edition: initial version"
git branch -M main
git remote add origin https://github.com/lndecastro/AI_Literacy_2027.git
git push -u origin main
```

### Option B — GitHub Desktop

**File → Add local repository →** choose the unzipped `AI_Literacy_2027` folder **→ create a repository** if asked **→ Commit to main → Publish repository**, selecting your existing `AI_Literacy_2027` repository (or let Desktop create it, unchecking "Keep this code private").

### Option C — Upload in the browser

1. In the new repository, click **uploading an existing file**.
2. Drag in **the contents** of the `AI_Literacy_2027` folder (not the folder itself) and commit.
3. Browsers often skip hidden folders, so check that `.github/workflows/deploy.yml` arrived. If it did not: **Add file → Create new file**, type the name `.github/workflows/deploy.yml`, paste the contents of that file from the package, and commit.

## 3. Turn on GitHub Pages

1. In the repository, go to **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**.

## 4. Run the first build

1. Go to the **Actions** tab. A run named *Build and deploy the Jupyter Book* starts after each push to `main`.
2. If the first run started before you turned on Pages and failed at the deploy step, open it and click **Re-run all jobs**.
3. A green check means the book is live at:

   **https://lndecastro.github.io/AI_Literacy_2027/**

The build treats warnings as errors, so a broken link or reference stops publication instead of going live.

## 5. Day-to-day editing

- Edit pages in `book/` on GitHub (pencil icon) or locally, then push to `main`. The site updates in 2–4 minutes.
- To draft changes without publishing, work on another branch. Every push to that branch builds the book; download the preview from the run's **Artifacts** section (`book-preview`), unzip it and open `index.html`.
- Read `CONTRIBUTING.md` before editing: module order lives in `book/_toc.yml`, cross-references use labels, and product details go only in the Landscape Snapshot.

## 6. Build on your own computer (optional)

```bash
cd AI_Literacy_2027
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter-book build book --all
```

Open `book/_build/html/index.html` in a browser.

## 7. Link from Canvas

Each module has a stable address that does not change if modules are renumbered later:

| Module | Address after the base URL |
| --- | --- |
| Introduction | `intro.html` |
| Getting Started | `getting_started.html` |
| 1 History | `ai_history.html` |
| 2 Branches | `ai_branches.html` |
| 3 How Machines Learn | `machine_learning.html` |
| 4 Generative AI and LLMs | `generative_ai.html` |
| 5 Ethics and Responsible AI | `responsible_ai.html` |
| 6 Prompt Engineering | `prompt_engineering.html` |
| 7 AI Agents and Agentic AI | `agentic_ai.html` |
| 8 Context Engineering | `context_engineering.html` |
| 9 Foundation Models and AI Tools | `foundation_models_tools.html` |
| 10 Case Studies | `case_studies.html` |
| Landscape Snapshot | `landscape_snapshot.html` |

Video placeholders in each module say that the link is added in Canvas at release. To embed a video in the book instead, replace the placeholder box with the video's embed code or link.

## 8. Archive the 2025 edition (recommended)

In the old `AI_Literacy` repository: **Releases → Draft a new release → Choose a tag**, type `edition-2025`, and publish. This records exactly what the 2025 edition contained. The old book stays online unchanged.
