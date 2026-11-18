# Competitor Benchmarking — Batch 2 Plan, Shortlist to 8–12, and Batch 3 Skill-Competition Candidates

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Date | 2026-11-17 |
| Memo requirement | "8–12 organization comparison matrix" across tokenization/investment and real-estate prize comparisons, kept separate (SRC-001 p.2) |
| Method | `research_methodology.md` v1.2 (pathways §10, lean process §11, access controls §6.9/§6.11) |
| Status | **Planning only. No external research performed for Batch 2 or Batch 3.** Q-19 and Q-20 unresolved; Batch 1 tool use (A-017) does not extend to later batches |
| Tracker task | T-042 (selection criteria + shortlist); research itself = T-046 / T-047 (blocked) |

## 1. Actual progress toward 8–12 organizations

> **Superseded 2026-11-17:** final counts are in `competitor_synthesis.md` §0 (8 qualifying organizations + 2 case studies; Raffall not counted). Figures below are the planning-time snapshot.

| Status | Count | Organizations |
|---|---|---|
| Researched — preliminary, with Critical gaps open | **3** | C-01 Lofty (A), C-04 Omaze (B), C-06 St. Jude Dream Home (C) |
| Research plan ready, not started | 2 | C-02 RealT (A), C-05 HGTV Dream Home (B) |
| In tracker, not planned | 1 | C-03 Propy — category unconfirmed (A-010) |
| Open slots | 6 | C-07 – C-12 |

**Progress: 3 of the minimum 8 (37.5%).** Even after Batch 2, the total would be 5. Reaching 8 needs Batch 2 plus at
least three more (proposal in §4). None of the three researched profiles is "complete" under methodology §8 while their
Critical gaps remain (Omaze G-01; St. Jude G-01/G-02; Lofty CF-03/CF-20 recorded as conflicts).

Coverage by pathway today: A investment 1 · B commercial prize 1 · C charity raffle 1 · **skill competition 0**.

## 2. Batch 2 scope and what it adds

| ID | Pathway | Direct comparator | Main differences to investigate (not duplication) | Plan |
|---|---|---|---|---|
| C-02 RealT | A | Lofty | Whether the operator acquires properties before selling interests (inventory exposure); what the token legally represents; custody and settlement asset; eligibility (U.S./non-U.S., accreditation); distributions; public records | `RealT/research_plan.md` |
| C-05 HGTV Dream Home | B | Omaze | A **free-entry, sponsor/media-funded** prize model vs. Omaze's paid entries; builder/brand partner roles; cash alternative; winner taxes; U.S. state-level rules referenced | `HGTV_Dream_Home/research_plan.md` |

Not repeated: the operating-model comparison (`04_Operating_Models/`) and market frameworks (`02_Market_Research/`).
Batch 2 findings will update those files only where a difference changes a hypothesis.

## 3. How Batch 2 can start (two routes — the researcher/HEARTH chooses)

| Route | Condition | Process |
|---|---|---|
| **R1 — Authorized tools** | HEARTH approves tools under Q-19 | §6.9 checklist per site → explicit URL allow-lists for any page-reading agent (§6.11) → second independent read for material quotes → captures to `_captures/` if scripted fetch is approved |
| **R2 — Researcher's manual browser reading** | Researcher instructs it (available per data_handling_log.md); site terms still apply | Researcher opens the must-capture documents listed in each plan; Claude assists only with local analysis of text the researcher saves locally |

Under both routes: no SEC EDGAR automated requests (Q-20); no public blockchain APIs (suspended); no accounts, entries,
purchases or contact; HEARTH identifiers never appear in any query.

## 4. Proposed shortlist to reach 8–12 (for HEARTH approval — Q-23)

Selection criteria (T-009/T-042): (1) fills a pathway or candidate-model gap; (2) adds a **difference** that could
change a HEARTH hypothesis; (3) public primary documents likely available; (4) jurisdictional contrast useful before
Q-02 is answered; (5) memo-named organizations first.

| Slot | Candidate (identity and relevance to verify) | Pathway | Why it is proposed | Batch |
|---|---|---|---|---|
| C-02 | RealT | A | Memo-named; acquisition and token-model contrast with Lofty | 2 |
| C-05 | HGTV Dream Home | B | Memo-named; free-entry, sponsor-funded contrast with Omaze | 2 |
| C-07 | **Genuine skill-competition comparable** (from §5) | Skill (B add-on, §10.3) | Model 13 has no evidence at all | 3 |
| C-03 | Propy | A or transactions (A-010) | Memo-named; first verify category from its own documents | 3 |
| C-08 | A non-token fractional platform (candidate: Arrived — *unverified lead*) | A | Tests H-003 (investors accept conventional records); offering-document contrast | 4 |
| C-09 | A large non-U.S. charity home lottery (candidates: Canadian hospital home lotteries or Australian prize-home lotteries — *unverified leads*) | C | Charity raffle at scale under a different regulatory setting; possible published financials | 4 |
| C-10 | A UK property "prize competition" operator using a question-based entry (candidate: Raffle House — *unverified lead*) | B / skill boundary | Contrast with Omaze's prize-draw characterization; whether a question element is "skill" is **for counsel only** | 4 |
| C-11 – C-12 | Reserve: a second skill comparable, or a co-ownership platform | — | Only if Batch 3–4 leave a pathway gap | — |

Reaching the minimum of 8: Batch 2 (2) + Batch 3 (2) + one of C-08/C-09/C-10. All names above are leads from
general knowledge, **not yet verified**, and are not evidence.

## 5. Batch 3 — genuine skill-competition comparables (identification plan)

**Why:** Model 13 (OM-03) rests on memo text and hypotheses only; H-013 is untested; R-024 needs facts about how
skill-based property contests are actually run.

**Inclusion criteria (all required):**
1. Prize is real property (or a property interest) of material value.
2. Official rules **state** that the outcome is determined by judged skill or merit (criteria, judges, scoring) — the
   researcher records what rules say and does not assess whether a contest is legally "skill".
3. Official rules or equivalent primary documents are publicly available (current or archived).
4. Within roughly the last 10 years, or older if it documents a clear outcome (completed, cancelled, refunded).

**Exclusions:** pure random draws; public-vote popularity contests unless rules define judged criteria (record as
borderline); contests where the prize is a commission or cash rather than property.

| Category | What it would show HEARTH | Candidate leads (*unverified*) | Search approach (when authorized) |
|---|---|---|---|
| S1 Essay or letter contests for a house, inn, farm or business property | Entry fees, judging, minimum-entry conditions and outcomes (e.g., cancellations, refunds) | Press-reported essay contests for small inns and homes in the U.S. (e.g., a Maine inn contest) | Official contest rules; archived rules; press only to locate rules |
| S2 Question-based UK property prize competitions | How "skill/knowledge" elements and free routes are presented by operators | UK home prize-competition operators (see C-10) | Operator rules; ASA rulings (described only) |
| S3 Design / creative competitions with a property prize | Judging panels, criteria, IP terms | Architecture or design contests awarding a built home or plot | Organizer rules |
| S4 Brand or media competitions awarding homes on judged entries | Sponsor-funded skill model (pairs with HGTV) | Builder- or brand-sponsored "win a home" contests with judged entries | Official rules |
| S5 Televised competitions with a property prize | Performance-judged format; production economics (context only) | TV formats awarding a home to a winning contestant | Official rules / contestant terms |

**Output of Batch 3 identification (step 1, before full research):** a list of 3–6 verified candidates with rule
links, then select one (or two) for full Pathway B + skill add-on research.

## 6. Tracker effects of this plan
- T-042 → Done (criteria, shortlist, Batch 3 identification plan).
- T-046 (Batch 2 research) and T-047 (skill comparable) remain **Blocked** (Q-19; Q-01 for scope).
- New kickoff question Q-23: approve the shortlist and whether non-U.S. comparables are in scope.
- Competitor Matrix: C-02/C-05 stay `Unresearched`; a note records that plans exist. No placeholder rows renamed until HEARTH approves (Q-23).

## 7. Batch 2 outcome and Batch 3 candidate leads (added 2026-11-17)

**Batch 2 executed 2026-11-17** (Q-19 confirmed by HEARTH lead, reported by the researcher). Results:
`RealT/`, `HGTV_Dream_Home/`, `comparison_C01_C02.md`, `comparison_C04_C05.md`. Both companies' own key pages refused
automated reads (403) — recorded as gaps for manual reading.

**Progress toward 8–12:** 5 organizations researched (C-01, C-02, C-04, C-05, C-06), all preliminary with Critical gaps
open. Coverage: investment 2 · commercial prize 2 · charity raffle 1 · **skill competition 0**. Minimum 8 needs three more.

**Batch 3 skill-competition candidates — identified from search results only (not opened, not profiled; all `Needs verification`).**

| # | Candidate | Category (§5) | Why it may be useful | Lead source (search result, not read) |
|---|---|---|---|---|
| K-1 | Essay contest offering a downtown property in Fredericksburg, Virginia (reported $200 fee; 250–500-word essay) | S1 | Recent U.S. fee-based judged contest for a property; judging criteria reportedly published | accessnewswire.com press release; fredericksburgfreepress.com |
| K-2 | Maine inn essay contests (reported 1993, 2015 and a 2023 round) | S1 | Repeated contests with outcomes; reported entry volumes and operational "headaches" | money.com; chiefmarketer.com |
| K-3 | Canadian house essay contest (reported $19 fee) | S1 | Non-U.S. jurisdiction; low fee/high volume design | mentalfloss.com; stalberttoday.ca |
| K-4 | Contest cancelled for insufficient entries with partial refunds (reported $250 fee, $230 refunded) | S1 (failure case) | Evidence of minimum-entry conditions and refund mechanics | money.cnn.com (2003) |
| K-5 | Washington State Gambling Commission brochure on essay contests | Regulator guidance (context, not a competitor) | Regulator description of how such contests operate and fail — **described only, no legal conclusion** | wsgc.wa.gov (2025-12 PDF) |
| K-6 | UK "win a house" competitions with a question element and free postal route (e.g., one operator offering a house from £10) | S2 | Contrast with Omaze; a tracker reports most such competitions since 2017 did not reach their target — demand-failure evidence | loquax.co.uk; which.co.uk; gamblingcommission.gov.uk guidance |

Next step when Batch 3 starts: robots/terms checks, read official rules for 3–6 candidates, then select one (or two)
for a Pathway B + skill add-on profile. Whether any contest is legally "skill" is for counsel (R-024).

## Recommendation
Ask HEARTH to decide Q-19 and Q-23 together; with approval, run Batch 2 and Batch 3 step 1 in parallel so that Model 13
has at least one verified comparable before the Day-10 checkpoint.

## Evidence
SRC-001 p.2; methodology v1.2; Batch 1 evidence logs (comparator columns in each plan).

## Risks
- Without Q-19, the competitor matrix stays at 3 organizations for Day 10.
- Skill-contest comparables may be few, old or poorly documented; Model 13 may remain thinly evidenced.
- Candidate names above may prove irrelevant once verified.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Which tools are authorized? | HEARTH lead | Q-19 | Before Batch 2 |
| Approve shortlist; non-U.S. comparables in scope? | HEARTH lead | Q-23 | Before Batch 3–4 |
| Is Model 13 in scope at all? | HEARTH lead | Q-01 | Kickoff |
| Manual reading route R2 now? | Researcher | Instruct or wait | This week |
