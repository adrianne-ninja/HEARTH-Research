# CLAUDE.md — HEARTH Research workspace

Instructions for Claude (and any assistant) working in this repository. The assignment memo
`01_Project_Materials/HEARTH_Adrianne_Research_Assignment.pdf` (**SRC-001**) is the source of truth
for scope, deliverables, timelines, responsibilities and limitations. When this file and the memo
conflict, the memo wins — flag the conflict.

## Project in one paragraph

Four-week research, feasibility and MVP discovery assignment for HEARTH, a real-estate-linked digital
platform concept. Adrianne (Research & Data Analyst) reports to the HEARTH project lead / founding team.
The goal is an evidence-based recommendation on operating model, commercial opportunity, regulatory
dependencies and MVP, supporting a founder go/no-go decision. See `README.md` for roadmap and deliverables.

## Non-negotiable boundaries

1. **No operating model is approved.** Model 12 (commercial free-entry sweepstakes), Model 04
   (charity-led raffle), Model 13 (genuine skill competition) and fractional/tokenized investment are
   *candidates under research*. Never write as if HEARTH has chosen one.
2. **No legal conclusions.** The researcher documents rules, evidence, gaps and questions. The researcher does
   **not** determine legal compliance, approve prize mechanisms, write binding legal terms, or certify
   that any structure is launch-ready (SRC-001 p.2, "Required limitation"). Never state or imply that a
   prize, entry, payment, token or investment structure is lawful. Phrase as questions for counsel.
3. **No invented data.** Do not fabricate market sizes, competitor facts, prices, fees, conversion
   rates, legal requirements or financial estimates. If evidence is missing, record a gap
   (`Gap — not yet sourced`) rather than a plausible-looking number.
4. **Do not assume revenue mechanics.** Paid entries, security issuance and transaction fees are not
   assumed to be available across every model (SRC-001 p.3).
5. **Decisions belong to HEARTH / specialists:** product vision, launch market, budget, pricing,
   capital, final prioritization, technical design, engineering estimates, legal/tax/regulatory advice
   (SRC-001 p.6).

## Evidence labels (use exactly these)

Every finding, assumption and table row carries one of:

| Label | Meaning |
|---|---|
| `Verified from memo` | Stated in SRC-001 or another HEARTH document; cite page |
| `Verified from primary source` | Confirmed from official rules, regulator material, provider docs, title references or published platform terms; cite URL + access date |
| `Secondary source` | From press, analyst or third-party summary; needs primary confirmation |
| `Estimate` | Calculated or approximated; show method and inputs |
| `Assumption` | Working premise adopted to proceed (e.g., schedule dates); must be confirmed by its owner |
| `Inferred` | Reasoned from evidence (e.g., inferred competitor economics); state the reasoning |
| `Hypothesis` | Untested belief to validate |
| `Stakeholder decision` | Decided by a named HEARTH owner; record who and when |
| `Open question` | Unknown; record owner and next action |
| `Example` | Illustrative placeholder only — not a finding |
| `Unknown` | Input HEARTH has not yet provided (e.g., geography, budget) |
| `Needs verification` | Conflicting or unconfirmed entry; do not rely on it until checked |
| `Unresearched` | Slot exists; no research done yet |

These match the wording already used in the original tracker (`Verified from memo`, `Unknown`, `Unresearched`).

## Research standards (SRC-001 p.5)

- Prefer primary sources: official rules, regulator material, provider documentation, property/title
  references and published platform terms.
- Date every time-sensitive claim; cite links at the point of use. Label estimates, market-size
  approximations and inferred competitor economics.
- Keep **one** assumptions-and-decisions register (tracker sheet `Assumptions Decisions`) with owner,
  status and evidence.
- Every source gets a `SRC-###` ID in the tracker `Source Log` before it is cited anywhere.
- Keep prize/sweepstakes and tokenization/investment segments **separate** — no combined market-size claim.
- Distinguish what a competitor offers from what HEARTH may legally or technically be able to offer.
- Deliver editable source files (spreadsheets, diagrams, slides), not screenshots alone.
- End every workstream output with **Recommendation / Evidence / Risks / Open questions**.
- Financial models: editable formulas, visible assumptions, no unexplained constants.
- Technology cost/complexity estimates are labeled "for technical verification".

## Data handling

- Company materials stay local in this repository. Do not upload, paste, or transmit HEARTH documents
  to external services, connectors, artifacts, or websites without explicit authorization.
- Do not `git push`, publish, deploy, or share. Commit only when asked.
- Do not install dependencies without asking (openpyxl is already available).
- Treat `01_Project_Materials/` as read-only inputs; do not edit originals.
- `01_Project_Materials/` is git-ignored (only its `README.md` is tracked) until HEARTH confirms its
  data-handling policy (A-013 / Q-09). Never `git add -f` files from it or weaken that ignore rule.
  When a new HEARTH document arrives, log it in the Source Log and list it in `01_Project_Materials/README.md`.
- No Git remote exists. Before any push, confirm with the researcher that trackers/READMEs (which
  summarize memo content) may leave the machine.
- Do not modify `00_Project_Management/HEARTH_Research_Tracker.xlsx` (original, preserved). The active
  tracker is `HEARTH_Research_Tracker_v2.xlsx`. If a `~$` lock file exists, the workbook is open in
  Excel — do not write to it.
- External web research only when the researcher asks for it.

## External research safeguards (added 2026-11-16 after incident DH-001)

- **Never include HEARTH's project name, internal documents, people's names or emails, the company domain, or
  internal identifiers (SRC/OM/A/R/Q/T numbers) in any external request** — URLs, search queries, request headers
  (User-Agent), form fields, or instructions to research sub-agents. Use only public terms about the subject.
- Use `03_Competitor_Analysis/tools/fetch.sh` for page retrieval (fixed neutral header; blocks identifiers).
  Do not edit its User-Agent.
- If a service asks automated clients to identify themselves (e.g., SEC EDGAR), **stop and ask the researcher** —
  never invent or insert a contact identity (Q-20).
- **Before any automated retrieval from a new site, complete the pre-retrieval checklist**
  (`03_Competitor_Analysis/research_methodology.md` §6.9): research-tool authorization (Q-19), the site's terms
  (scraping/automated-access clauses), `robots.txt`, and an identifier check. If terms prohibit automated access,
  read individual pages only, or stop and ask.
- Never bypass logins, paywalls, CAPTCHAs, rate limits or other access restrictions; never create accounts or
  contact organizations.
- Raw captures of third-party pages go in the git-ignored `03_Competitor_Analysis/_captures/`.
- Log any possible data-handling issue in `00_Project_Management/data_handling_log.md` and tell the researcher
  immediately.

## Conventions

- IDs: sources `SRC-###`, assumptions/decisions `A-###`, legal/risk `R-###`, kickoff questions `Q-##`,
  tasks `T-###`, customer hypotheses `H-###`, operating models `OM-##`, competitors `C-##`.
- Dates: ISO `YYYY-MM-DD`.
- Default owner for research tasks: `Adrianne (Research analyst)`. Use role names for HEARTH people
  until names are confirmed.
- New documents start from `00_Project_Management/templates/`.
- Weekly reports → `00_Project_Management/weekly_reports/`; meeting notes →
  `00_Project_Management/meeting_notes/` named `YYYY-MM-DD_<meeting>.md`.

## Folder map

`00_Project_Management` · `01_Project_Materials` · `02_Market_Research` (WS-A) ·
`03_Competitor_Analysis` (WS-B) · `04_Operating_Models` + `05_Legal_and_Risks` (WS-C) ·
`06_Financial_Analysis` (WS-D) · `07_MVP_Requirements` (WS-E) · `08_Technology_Research` (WS-F) ·
`10_Data_Analysis_and_Simulation` (WS-G) · `09_Final_Deliverables`
