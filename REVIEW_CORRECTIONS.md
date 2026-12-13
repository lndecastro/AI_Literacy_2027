# Review corrections — December 2026

Corrections applied to the 2027 Edition (base commit `71791be`) in response to two reviews dated December 11, 2026:

- **Audit A:** *Academic, Instructional and Technical Audit* (IDs such as M3-02, CASE-03, TECH-04).
- **Audit B:** *Review Report: Live Site Analysis and Recommended Adjustments*.

The strict build (`jupyter-book build book --all -W -n --keep-going`, Jupyter Book 1.0.4.post1) succeeds with no warnings after these changes.

Status key: **Done** · **Partly done** (what remains is stated) · **Open** (needs a decision or access outside this repository).

## 1. Program introduction, assessment and Getting Started

| ID | Status | Change |
| --- | --- | --- |
| INT-01 (P1) | Done | `intro.md` and `case_studies.md` now state the same rules: overall grade ≥ 70%; capstone ≥ 70/100 rubric points; responsible-use criterion is pass/fail, scored outside the 100 points; one resubmission within two weeks. The 10 points formerly given to responsible use were redistributed: Problem definition 15 → 20, Verification 20 → 25. **Mirror these rules in Canvas.** |
| INT-02 (P0, conditional) | Open | Canvas package not in the repository: pre-assessment, graded quizzes, practical-exercise instructions and scoring, capstone rubric, facilitator answer keys. Intro now states that graded Canvas quizzes use different questions from the public knowledge checks. |
| INT-03 (P2) | Partly done | Instructor profile now names the Stanford–Elsevier science-wide author database (Ioannidis et al.) with a link. **Add the year of the edition in which you are listed.** |
| START-01 (P1) | Done | Account creation is conditional on eligibility, age, region and institutional rules, with an instructor-provided alternative pathway. |
| START-02 (P1) | Done | New note: privacy settings do not authorize sharing confidential or regulated data. |
| PED-01 (P1) | Partly done | Every activity in Modules 1–9 is now labeled Required, Recommended or Optional, with a time estimate; the intro explains that 15–20 hours covers required activities. **Validate the estimate with the first cohort.** |
| FRAME-01 (P2) | Done | New "After this program" section in the intro. |
| DOL delivery principles | Done | Intro now says the program is *designed around* the seven principles and that some depend on delivery in Canvas. |
| FRAME-02 (P2) | Open | Internal mapping of delivery principles to activities and evidence (for institutional reporting). |

## 2. Scientific and conceptual corrections

| ID | Status | Change |
| --- | --- | --- |
| M1-01 | Done | AlphaFold (2020) moved to the 2020–2023 section. |
| M1-02 | Done | 1955 Dartmouth proposal distinguished from the 1956 workshop; proposal added to Further reading. |
| M1-03 | Done | No implication that generative AI replaced predictive AI or that agents first appeared in 2024; knowledge-check answer and takeaway revised. |
| M1-04 | Done | "A field formally established in the 1950s". |
| Analyze → create → act | Done | Replaced with the recommended wording and a note that it is a teaching summary, not a historical sequence. |
| M2-01 | Done | Agentic AI described as a system design; not every agent uses ML, symbolic planning or memory. Knowledge check and takeaway aligned. |
| M2-02 | Done | Search defined broadly (solutions, configurations, classifications, action sequences). |
| M2-03 | Done | "Learns patterns, representations or behaviors from data and experience". |
| M2-04 | Done | Fuzzy systems represent vagueness and degrees of membership; distinguished from probability. |
| M2-05 | Done | Data and hardware needs depend on architecture, task and training strategy. |
| M2-06 | Done | Table column renamed "Area or approach". |
| M3-01 | Done | Transfer learning includes fixed feature extractors and other reuse strategies. |
| M3-02 | Done | Federated learning reduces some risks but does not guarantee privacy; table and figure updated; Kairouz et al. (2021) added. |
| M3-03 | Done | Hybrid learning combines methods or representations. |
| M3-04 | Done | Pretraining is usually the most compute-intensive single stage; post-training and cumulative inference costs noted. |
| M3-05 | Done | Training, validation and test sets; warning against reusing the test set. |
| M3-06 | Done | Majority-class classifier described as an inadequate spam detector. |
| M3 knowledge check | Done | Cost question replaced with pretraining vs post-training. |
| M4-01 | Done | Traditional and narrow AI distinguished. |
| M4-02 | Done | "Most contemporary generative LLMs". |
| M4-03 | Done | Causal attention: tokens attend to earlier tokens. |
| M4-04 | Done | Reasoning-model gains qualified. |
| M4-05 | Done | Model defined as a trained computational system mapping inputs to outputs. |
| M4-06 | Done | Knowledge cutoff: no guaranteed access to updated facts without retrieval. |
| M4-07 | Done | Local execution does not by itself keep data on the device. |
| M5-01 | Done | Opt-out is not authorization; institutional approval still applies. |
| M5-02 | Done | Artistic style not ordinarily protected by US copyright in itself; other rights may apply; U.S. Copyright Office report added. |
| M5-03 | Done | Responsibility shared among developers, deployers and users by role; knowledge check and takeaway aligned. |
| M5-04 | Done | Environmental footprint replaced with the recommended wording. |
| M5-05 | Done | Employment effects described as an open empirical question. |
| M5-06 | Done | "Educational overview, not legal advice" note; links to primary sources (EUR-Lex, NIST, DOL, EC/OECD, U.S. Copyright Office). |
| M6-01 | Done | Exercise 2 split into Version A (reasoning mode, same prompt) and Version B (prompt wording, same mode), three runs each. |
| M6-02 | Done | Exercise 3: all four prompts request the same four outputs (top three countries, totals, largest segment per country, verification method); only the technique varies. Note on the ` Sales` column's leading space. |
| M6-03 | Done | Few-shot example uses gender-neutral phrases. |
| M6-04 | Done | Core activity requires three runs per version, averaged; small-sample caveat. |
| M6-05 | Done | Verification scales with risk. |
| M7-01 | Done | Broad agent definition first; anatomy table relabeled as modern LLM-powered agents. |
| M7-02 | Done | Models produce text and, if multimodal, other media; they cannot act on their own. |
| M7-03 | Done | MCP described with the recommended wording; compatibility does not guarantee interoperability. |
| M7-04 | Done | Host, clients and servers distinguished in the Going deeper box. |
| M7-05 | Done | Duration added as a dimension separate from autonomy. |
| M7-06 | Done | New table: instruction-level control, application-level approval, permission-level restriction. |
| M7-07 | Done | Common practical requirement: every learner completes Activity C with a real AI assistant (any free chat assistant). |
| M7-08 | Done | Activity A accessible path audits Outcome B against its brief and compares the briefs, not the outcomes. |
| M8-01 | Done | Prompt engineering not limited to one message; comparison table revised. |
| M8-02 | Done | User-provided role prompting distinguished from system instructions. |
| M8-03 | Done | Exercise 1 renamed "Source-grounded answering: experiencing the retrieve-and-generate workflow", with an explanation that it does not reveal the tool's internal architecture. |
| M8-04 | Done | Abstract attributed to de Castro (2007), *Physics of Life Reviews*. **Please confirm this is the source.** |
| M8-05 | Done | No-subscription alternatives for Exercises 2 and 3. |
| M8-06 | Done | Data-authorization check before uploading; public or synthetic fallback. |
| M8-07 | Done | Table distinguishing four removal and deletion operations. |
| M9-01 | Done | "Trained once" and "most of the cost" removed. |
| M9-02 | Done | Open Source AI Definition 1.0 explained and cited. |
| M9-03 | Done | Generalized capability ranking removed. |
| M9-04 | Done | Cloud deployment described as access to greater resources, not necessarily a more capable model. |
| M9-05 | Done | Source-grounded notebooks described as intended behavior, not a guarantee. |
| M9-06 | Done | Controlled comparison controls or records model, reasoning mode, tools and memory. |
| M9-07 | Done | Names described as imperfect signals; small samples illustrate variability, not systematic bias (also Audit B). |

## 3. Module 10 and case materials

| ID | Status | Change |
| --- | --- | --- |
| CASE-01 (P2) | Done in book | Learners sort test questions into answerable, absent and false-premise types; declining to invent is rewarded. Facilitator sheet belongs in the private guide. |
| CASE-02 (P1) | Done | Draft label required; disputed medication not presented as approved; warning that the conflict blocks release and must not be resolved by AI or learner. |
| CASE-03 (P0) | Done | Privacy screening and redaction moved to step 1, before any upload; `company_brief.md` updated to match. |
| CASE-04 (P1) | Done | Codebook before counting; per-comment labels; labeled export; three-part verification (classification, counts, conclusions). Knowledge check revised. |
| CASE-05 (P1) | Done | Bulletin covers the full monitoring period, June 2–October 13, 2026; `data_notes.md` updated. |
| CASE-06 | Open (private) | Reference results (full-period maxima and the three data issues) belong in the private facilitator guide. FWC category boundaries must be checked against current official definitions before release. |
| CASE-07 (P2) | Done | Poster concepts are written design concepts with specified colors, checked contrast ratio and alt text; image generation optional; `brand_brief.md` updated. |
| CASE-08 (P1) | Partly done | Case 6 files and text labeled as constructed simulations; source classification includes "not found" vs "fabricated" distinction. **Instructor-only answer key still to be written** (private). |
| CASE-09 (P1) | Done | Bring Your Own Task requires an approved proposal covering six points. |
| PED-02 (P2) | Done | A Case 6 capstone must go beyond the Module 7 guided analysis. |
| Labels | Done | New labels `case-agentic` and `capstone`; case steps table uses semantic references. |
| TECH-08 (P2) | Done | `scripts/build_archives.py` regenerates both ZIPs; both regenerated and integrity-checked. |

## 4. Landscape Snapshot

| ID | Status | Change |
| --- | --- | --- |
| SNAP-01 (P1) | Done | All platform entries labeled as applications, with a "Models used" column. |
| SNAP-02 (P1) | Done | NotebookLM described as designed for source grounding, still requiring verification. |
| SNAP-03 (P1) | Done | Open-weight status described per release; note that it is decided model by model. |
| SNAP-04 (P1) | **Open** | The August 2026 sections (models, platforms) were **not** re-verified, so their dates were deliberately left unchanged. Refresh before launch. |
| SNAP-05 (P2) | Done | EUR-Lex links for the AI Act (Reg. 2024/1689) and the AI Omnibus (Reg. 2026/1744, OJ July 24, 2026, in force July 27, 2026); NIST AI 100-1 DOI. |
| SNAP-06 (P2) | Done | Links to MCP documentation, A2A protocol and AGENTS.md; examples of deep-research agents. |
| SNAP-07 (P2) | Done | Documentation or help link for each provider and application (Meta AI has none listed). |
| SNAP-08 (P2) | Done | NotebookLM separated from the Gemini app. |
| Maintenance rule | Done | Review dates change only after an actual check (also added to `CONTRIBUTING.md`). |

## 5. Figures

| ID | Status | Change |
| --- | --- | --- |
| VIS-01 (P1) | Done | New timelines in the newer style: `Timeline_1950_2000.png` (corrects "Dartmouth Conference coins AI") and `Timeline_2006_2026.png` (transformer, generative AI, reasoning models, agents, ending 2026). |
| Legacy figures | Done | `LearningStrategies2027.png` (removes "preserves data privacy") and `ContextEngineering2027.png` (role design, not "system role design"). Legacy files removed. Source: `scripts/draw_figures.py`. |
| VIS-02 (P2) | Open | Check the rendered book in light and dark themes and on mobile. Remaining legacy-style figures: `LearningCycle.png`, `PromptAnatomy.png`, `PromptTypes.png`, `IterativePrompt.png`. |
| VIS-03 (P2) | Done | Descriptive alternative text for all 12 figures. |

## 6. Repository and technical

| ID | Status | Change |
| --- | --- | --- |
| TECH-01 (P1) | Done | All in-text cross-module references in prose now use `` {ref}`module-…` `` without hard-coded numbers. Numbers remain intentionally in titles, tables, the EC/OECD framework mapping and the learning-journey figure and its alt text. |
| TECH-02 (P2) | Done | `CONTRIBUTING.md` lists what must change by hand when renumbering. |
| TECH-03 (P2) | Done | README shows https://lndecastro.github.io/AI_Literacy_2027/. |
| TECH-04 (P2) | Done | `requirements.txt` pins `jupyter-book==1.0.4.post1` (the version used for the passing strict build). |
| TECH-05 (P1) | Partly done | Strict build passes locally with no warnings. **Keep the GitHub Actions log for the release checklist.** |
| TECH-06 (P2) | Done | Author-name rule in `CONTRIBUTING.md`; existing files already consistent. |
| TECH-07 (P1) | Open | Confirm the 2025 edition still resolves at its original URL and Canvas links point to the intended edition (Audit B: check every old 2025 URL). |
| TECH-09 (P2) | Open | Choose a license for original text, synthetic data and figures. |
| TECH-10 (P1) | Open | Live-site QA: navigation, external links (several new links were added), downloads, mobile layout. |

## 7. References

| ID | Status | Change |
| --- | --- | --- |
| REF-01/04/06 | Partly done | Added: Dartmouth proposal, Jumper et al. (AlphaFold, DOI), Kairouz et al. (federated learning, DOI), U.S. Copyright Office Part 2, de Castro (2007, DOI), Open Source AI Definition 1.0, MCP architecture documentation. |
| REF-02 | Partly done | de Castro & Ferrari (2016) corrected to its Portuguese title with English translation. Full check of all authors, titles, years, DOIs and arXiv IDs remains. |
| REF-03 (P1) | Open | Verify regulatory statements immediately before publication, in particular the Executive Order 14365 entry and its Federal Register link. |
| REF-05/07 | Open | Attribution of third-party figures; separating supporting citations from further reading. |

## 8. Operational items from Audit B (outside the book)

- Lock the Spring 2027 term calendar and the release-week table.
- Assign a scientific reviewer for each module freeze (especially Modules 4, 5, 7 and 9).
- Cap video parts at 8–12 minutes.
- Finalize the Case 4 data source and any partner permission for Case 3.
- Produce minimal facilitator notes and answer keys for Modules 1–4 before Week 1.
- Plan the first Snapshot update right after the calendar is confirmed.
- Run the first cohort as a soft pilot for the Module 7 exercises and the capstone.

Answer keys and reference results (Module 6 country totals, Module 8 policy answer, Case 4 maxima) are **not** included in this public repository. Keep them in the private facilitator guide.
