# HEARTH Research, Feasibility & MVP Product Discovery

| Field | Value | Source |
|---|---|---|
| Researcher | Adrianne Tsai — proposed role: Research & Data Analyst | SRC-001 (memo p.1) |
| Reports to | HEARTH project lead / founding team | SRC-001 (memo p.1) |
| Working period | 4 weeks; first decision checkpoint at end of business day 10 | SRC-001 (memo p.1) |
| Memo date | 16 Nov 2026 (internal working brief, 7 pages, sections 01–08) | SRC-001 |
| Memo status | **Proposed** research scope for team review — not a legal opinion, employment contract, finalized operating model or development commitment | SRC-001 (memo p.7) |
| Workspace created | 2026-11-16 | — |

**SRC-001** = `01_Project_Materials/HEARTH_Adrianne_Research_Assignment.pdf` (the assignment memo; source of truth for scope).

> **Confidential materials are not in Git.** Everything in `01_Project_Materials/` except its `README.md` is
> excluded by `.gitignore` and kept only on the researcher's machine until HEARTH confirms its data-handling
> policy (tracker `A-013`, `Q-09`). A clone of this repository will not contain the memo.

## Project context

HEARTH is exploring a real-estate-linked digital platform. Previous concepts include tokenized ownership/investment and real-estate prize or entry structures. **No product or launch structure is approved** until the commercial mechanics, legal framework, funding and operational feasibility are validated. (SRC-001 p.1)

## Objective

Produce an evidence-based recommendation on HEARTH's viable operating model, commercial opportunity, regulatory dependencies and minimum viable product — enabling founders to make a go/no-go decision and giving product and technical leads a scoped, testable starting point. (SRC-001 p.1)

### Core questions (SRC-001 p.1)

1. Who is the target customer, what problem is solved, and what evidence supports demand?
2. Which operating model is plausible, economically sustainable and appropriate for specialist legal review?
3. What must HEARTH's first usable product do — and what should explicitly wait?
4. What are the critical costs, risks, integrations and dependencies before a pilot?

## Workstreams → folders

| WS | Workstream (SRC-001 pp.2–3) | Memo output | Folder |
|---|---|---|---|
| A | Market opportunity & target users | 2–3 page market brief, target-segment hypotheses, prioritized interview/question list | `02_Market_Research/` |
| B | Competitor & comparable-platform benchmarking | 8–12 organization comparison matrix, screenshots/links, key learnings, differentiation opportunities | `03_Competitor_Analysis/` |
| C | Operating model, regulatory research & risk | Operating-model decision matrix, money-flow diagram, legal questions list, risk register for counsel review | `04_Operating_Models/` + `05_Legal_and_Risks/` |
| D | Business model & unit economics | Financial assumptions register, editable unit-economics workbook | `06_Financial_Analysis/` |
| E | MVP product research & feature requirements | MVP PRD, user flows, feature priority matrix, draft product roadmap | `07_MVP_Requirements/` |
| F | Technology & provider feasibility | Options matrix, draft architecture diagram, technical assumptions, questions for engineering | `08_Technology_Research/` |
| G | Data analysis & pilot simulation | Reproducible spreadsheet/model, executive summary of feasibility drivers | `10_Data_Analysis_and_Simulation/` |

Other folders:

- `00_Project_Management/` — research tracker, Week 1 plan, `templates/`, `weekly_reports/`, `meeting_notes/` (the last two hold a `.gitkeep` until first use)
- `01_Project_Materials/` — assignment memo and HEARTH-provided materials (read-only inputs; **local only, not tracked in Git**)
- `09_Final_Deliverables/` — final versions of deliverables 01–07

Each workstream folder contains a `README.md` describing its scope.

## Four-week roadmap (SRC-001 p.6)

Dates assume Day 1 = Mon 16 Nov 2026 and a Mon–Fri week with no holidays. **These dates are an assumption — confirm with the HEARTH lead** (US Thanksgiving falls on Thu 26 Nov 2026, which could move Day 10 if it is observed).

| Week | Assumed dates | Work focus | Checkpoint / output |
|---|---|---|---|
| 1 | 16–20 Nov | Kickoff; retrieve existing HEARTH materials; market/user mapping; initial competitor and model comparison | Source log, assumptions register, outline of candidate paths |
| 2 | 23–27 Nov | Complete model comparison, first-pass legal questions, risk map and financial assumptions; define pilot alternatives | **Day-10 feasibility checkpoint** |
| 3 | 30 Nov–4 Dec | MVP user flows and feature inventory; provider/build-vs-buy research; spreadsheet simulation | Draft PRD, feature matrix, editable economics model |
| 4 | 7–11 Dec | Validate missing evidence, refine technical dependencies, score alternatives, synthesize decision materials | Final research dossier, PRD, model workbook and presentation |

### Day-10 feasibility checkpoint

- **When:** end of business day 10 (assumed Fri 27 Nov 2026 — to confirm).
- **Output:** shortlist of viable research directions and documentation of unresolved gates. (SRC-001 p.6)
- **Meeting:** Day-10 review, 45–60 min — leadership decides which operating models deserve deeper MVP work. (SRC-001 p.6)

### Collaboration cadence (suggested in SRC-001 p.6)

- Kickoff (60 min): HEARTH lead explains current concept, known constraints, decision owners and accessible documentation.
- Two short check-ins per week (20–30 min): blockers, emerging evidence, model changes, research priorities.
- Day-10 review (45–60 min).
- Final review (60 min): Adrianne presents; legal, product and technical owners accept or revise follow-on scope.

## Required deliverables (SRC-001 p.5)

| # | Deliverable | Minimum contents | Acceptance standard |
|---|---|---|---|
| 01 | Research dossier | Market, users, opportunities, sources and assumptions | Decision-useful synthesis; dated, traceable citations |
| 02 | Comparison matrix | Competitors plus alternative operating models | Clear dimensions, pros/cons and evidence links |
| 03 | Legal / risk questions | Jurisdiction scope, rule mapping, risks, required counsel answers | Flags unknowns; never asserts approval |
| 04 | Financial workbook | Pilot unit economics, money flow, cases and sensitivity tables | Editable formulas, visible assumptions, no unexplained constants |
| 05 | MVP PRD | Roles, flows, features, prioritization and acceptance criteria | MVP vs later phases, dependencies, clear exclusions |
| 06 | Technology options | Architecture sketch, vendors, integrations, build/buy assessment | Cost/complexity estimates labeled for technical verification |
| 07 | Final decision deck | Recommendation, alternatives, evidence, risks and next decisions | 10–15 slides, concise, defensible conclusions |

The final presentation ends with a one-page decision summary: preferred operating model (if supportable), rejected alternatives, evidence strength, top five unresolved risks, pilot economics, recommended MVP scope, dependencies, approximate implementation bands for specialist validation, and specific approvals required next. (SRC-001 p.7)

### Definition of completion (SRC-001 p.5)

HEARTH can (1) evaluate at least two defensible paths, (2) identify the legal and operational go/no-go gates, (3) review a coherent pilot economics model, and (4) hand a prioritized MVP specification to product and engineering for validation.

## Required inputs from the HEARTH team (SRC-001 p.6)

Existing concept briefs and diagrams · desired launch geography · preliminary property and customer assumptions · current RWA/tokenization assets · available technical stack · planned pilot budget · an owner who can resolve open product decisions.

Status of each input is tracked in the tracker's **Kickoff Questions** and **Assumptions Decisions** sheets.

## Key working files

| File | Purpose |
|---|---|
| `00_Project_Management/HEARTH_Research_Tracker_v2.xlsx` | Active tracker: tasks, source log, assumptions & decisions register, competitor matrix, operating models, customer hypotheses, legal/risk questions, kickoff questions |
| `00_Project_Management/HEARTH_Research_Tracker.xlsx` | Original tracker, preserved unchanged (superseded by v2) |
| `00_Project_Management/Week1_Plan.md` | Daily Week 1 tasks and deliverables |
| `00_Project_Management/Week2_Plan.md` | Week 2 plan: immediate vs. blocked tasks, Day-10 checkpoint |
| `00_Project_Management/management_decision_brief.md` | One-page list of leadership inputs needed |
| `00_Project_Management/weekly_reports/Week1_Research_Summary.md` | Week 1 executive report (final, 2026-11-17) |
| `00_Project_Management/templates/` | Reusable Markdown templates (market research, competitor profile, operating model, risk research, meeting notes, weekly report) |
| `01_Project_Materials/README.md` | Index of HEARTH-provided inputs; the inputs themselves are local only |
| `03_Competitor_Analysis/research_methodology.md` | WS-B competitor method: 20 dimensions, evidence label + claim type, source tiers, conflict handling |
| `03_Competitor_Analysis/Lofty/` | Pilot competitor study (C-01): executive summary, evidence log, profile, customer journey, HEARTH implications |
| `03_Competitor_Analysis/comparison_C01_C04_C06.md` | Preliminary comparison: Lofty vs. Omaze vs. St. Jude Dream Home |
| `03_Competitor_Analysis/competitor_synthesis.md` | **Final preliminary competitor synthesis: 8 qualifying organizations + 2 case studies** (Raffall researched, not counted) |
| `03_Competitor_Analysis/<Org>/` | Per-competitor evidence logs and executive summaries (Lofty, RealT, Propy, Omaze, HGTV Dream Home, St. Jude, Arrived, Rafflebox; Skill_Competitions; Raffall) |
| `02_Market_Research/` | WS-A: market research brief, customer segmentation, market opportunity framework, customer hypotheses, interview questions, research source plan |
| `04_Operating_Models/` | WS-C: preliminary model comparison (incl. operator / platform / hybrid roles), money flows, candidate-paths outline |
| `06_Financial_Analysis/pilot_variables.md` | WS-D/G variable dictionary (no values) |
| `07_MVP_Requirements/preliminary_feature_inventory.md` | WS-E preliminary feature inventory (not a PRD) |
| `00_Project_Management/data_handling_log.md` | Data-handling incidents, retrieval-method status and research safeguards (DH-001 – DH-005) |
| `CLAUDE.md` | Research standards and boundaries for AI-assisted work in this repo |
| `.gitignore` | Excludes confidential materials, credentials, OS/Office temp and lock files, local editor settings |

## Version control

Local Git repository only. **No remote is configured; do not push** until HEARTH approves where this
repository may live (`Q-09`). Before any push, also confirm whether the trackers and READMEs — which
summarize memo content — may leave the researcher's machine.
