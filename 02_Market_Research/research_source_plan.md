# Research Source Plan — Market Sizing and Customer Evidence (Workstream A)

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Date | 2026-11-17 |
| Status | **Plan only. None of these sources has been accessed for this workstream; no SRC-IDs assigned yet.** Existence, coverage, cost and terms of use must be checked before use |
| Retrieval constraints | Per `00_Project_Management/data_handling_log.md` (status 2026-11-16): scripted fetch, public APIs and automated SEC requests are **suspended**; page-reading tools need Q-19; manual browser reading is available. Every new site goes through the pre-retrieval checklist (`03_Competitor_Analysis/research_methodology.md` §6.9). Paid datasets need budget approval (Q-04, Q-22). Searches use public subject terms only — never HEARTH identifiers (CLAUDE.md) |
| Geography | Sources are listed for the U.S. and Great Britain because existing competitor evidence covers them; **this is not a launch-market assumption** (Q-02). Equivalent sources are needed for whatever geography HEARTH chooses |

Priority uses the project scale: **Critical** (needed for a Day-10 path decision) · **High** · **Medium** · **Low**.
"Access" = expected access type, to be verified.

## 1. Secondary datasets and public records

| ID | Source (candidate) | Publisher type | Framework | What it could provide | Feeds | Access (to verify) | Constraint | Priority |
|---|---|---|---|---|---|---|---|---|
| DS-01 | Household finance survey data (e.g., the U.S. Federal Reserve Survey of Consumer Finances) | Central bank | A | Share of households holding investment assets and real estate; wealth bands | TAM (A) | Public download | Manual download; method check | Medium |
| DS-02 | Investor-behaviour surveys (e.g., FINRA Foundation national financial capability study) | Regulator foundation | A | Retail investing participation; attitudes to risk and new products | TAM/SAM (A); H-003 | Public | Manual | Medium |
| DS-03 | Offering filings for online real-estate offerings (SEC Form C / Form 1-A / Form D; SEC crowdfunding data sets) | Regulator | A | Amounts raised, investor counts, issuers | TAM/SOM (A) | Public | **Automated SEC access suspended (Q-20)**; manual browser reading only | High |
| DS-04 | Tokenized real-world asset trackers (public dashboards of tokenized real estate) | Private data provider | A | Value and count of tokenized property offerings | Context (A) | Public web; terms vary | Terms and automated-access check; self-reported data | Medium |
| DS-05 | Fractional platforms' own disclosures (Lofty done; RealT, Propy per T-009) | Competitors | A | Self-reported investors, volumes, fees | Cross-check only | Public pages | Q-19 for tools; T-009 scope | High |
| DS-06 | Property value and rent data (public price indices; county assessor/recorder records; HM Land Registry price-paid data) | Government | A, B, C, D | Property price bands; rent levels; eligible property counts | V-001, V-101; SAM supply | Public | Geography needed first | High |
| DS-07 | Population and household data (e.g., U.S. Census ACS; ONS) | Government | B, C, D | Adults and households by area, income, tenure | V-010; TAM/SAM | Public | Manual | High |
| DS-08 | Lottery and gambling participation statistics (state lottery annual reports; UK Gambling Commission participation statistics) | Regulators | B, C | Participation rates and spend on chance-based products (context; may not cover free-entry prize draws) | TAM (B, C) context | Public | Coverage of prize draws to verify | High |
| DS-09 | Omaze UK filed full accounts (to 31 Dec 2025) at Companies House | Registry | B | Revenue, prize and marketing costs, charity payments | Cross-check; WS-D benchmark | Public PDF | **Manual reading only** — automated reads of Omaze sites suspended (DH-003); Companies House terms to check | Critical |
| DS-10 | Other property-prize operators' filed accounts (operators identified in T-009) | Registry | B | Same as DS-09 for other operators | TAM bottom-up (B) | Public | Operators to identify first | High |
| DS-11 | Search-interest and app-store indicators | Private platforms | A, B, C, D | Relative interest trends (not volumes) | Demand signal only | Public web | Terms/automated-access check; relative indices only | Low |
| DS-12 | Fundraising Regulator register and complaints guidance (UK) | Regulator | B | Registration status of operators | Context | Public | Manual | Low |
| DS-13 | State charitable-gaming / raffle authority records (e.g., authorities shown on St. Jude pages: Georgia, Kentucky, California, Tennessee, Virginia) | Regulators | C | Licence counts; whether gross receipts are published | TAM (C) bottom-up | Public (varies by state) | Manual; meaning of licences is for counsel (R-021) | High |
| DS-14 | Nonprofit tax filings (U.S. Form 990 incl. fundraising/gaming schedule; e.g., ALSAC) | IRS / filing aggregators | C | Raffle/gaming gross receipts and expenses per nonprofit | TAM (C); St. Jude G-04 | Public | **Agents must not use disallowed aggregator paths (DH-002)**; manual reading | Critical |
| DS-15 | St. Jude campaign pages, rules and T&C per market | Competitor | C | Ticket caps, sell-out, refunds (G-01–G-03, G-07) | V-016, V-070 cross-check | Public | **Manual browser reading only** (DH-002) | Critical |
| DS-16 | Charity registers (U.S. state charity registries; Charity Commission for England and Wales) | Regulators | C | Count and size of nonprofits able to partner | Supply side (C) | Public | Manual | Medium |
| DS-17 | Other charity home-raffle programmes (identified via T-009) | Charities | C | Programme count, ticket prices, sell-through | TAM (C); cross-check | Public | Identify first | Medium |
| DS-18 | Press and public reporting of past property-prize skill competitions (essay, design, other) | Media | D | Case list: entrants, fees, outcomes, disputes | Framework D census | Public | Press = `Secondary source` — needs primary confirmation | High |
| DS-19 | Public prize-competition platforms and organizers (adjacent paid competitions) | Organizers | D | Entry-fee and participation patterns | Context (D) | Public | Relevance to property prizes uncertain | Low |
| DS-20 | Skill-competition comparable (one organization, T-009) | Competitor | D | Rules, judging, fees, transfer | Model 13 evidence | Public | Q-19; T-009 | Critical |
| DS-21 | Real-estate professional statistics (association membership surveys; state licensing counts) | Associations / regulators | All | Agent counts; referral practices | Segment 6 | Public / paid | Budget | Low |
| DS-22 | Title-industry data (e.g., American Land Title Association market data) | Trade association | All | Provider landscape for WS-F | Segment 7 | Public / members | Manual | Low |
| DS-23 | Sponsorship spending reports | Industry analysts | B, C, D | Sponsorship norms (context) | V-040 context | Usually paid | Budget (Q-22) | Low |

## 2. Primary research (not started — no contact until authorized)

| ID | Method | Segments | Purpose | Dependency | Priority |
|---|---|---|---|---|---|
| PR-01 | Semi-structured interviews | Property owners/builders | Owner terms (H-001, H-015) → funding exposure | Q-18 permission and disclosure identity; Q-16 existing contacts | Critical |
| PR-02 | Semi-structured interviews | Prize participants (a, b, c) | Motivation, trust, past spend (H-002, H-008, H-013) | Q-18 | Critical |
| PR-03 | Semi-structured interviews | Nonprofits | Partnership willingness and role (H-006) | Q-18; R-025 framing | High |
| PR-04 | Semi-structured interviews | Individual investors | Fractional interest demand (H-003, H-016) | Q-18 | High |
| PR-05 | Semi-structured interviews | Sponsors | Contribution forms (H-004) | Q-18 | High |
| PR-06 | Short survey | Participants, investors | Quantify behaviours and trust drivers after interviews | Q-18; panel budget Q-22; privacy review (Q-09) | Medium |
| PR-07 | Provider conversations | Title/escrow, processors (WS-F) | Gating roles (H-005) | Q-18; WS-F | High |
| PR-08 | Pre-launch interest test (landing page) | Participants/investors | Behavioural conversion signal | **Counsel review before any public offer-like test**; HEARTH approval | Low (later) |

## 3. Sequencing
1. **Now (no retrieval needed):** this plan; interview guides; definitions.
2. **After Q-19 / Q-02:** manual reading of DS-09, DS-14, DS-15 (close Critical competitor gaps); DS-06/07 for chosen geography.
3. **After Q-18:** PR-01, PR-02, PR-03 first.
4. **Week 2–3:** DS-03, DS-08, DS-13 for TAM/SAM; DS-18/20 for Model 13.

## Recommendation
Resolve Q-19 and Q-02 first; then read the three Critical manual sources (DS-09, DS-14, DS-15), which also close
Batch 1 gaps, before broader market-size datasets.

## Evidence
SRC-001 pp.2, 5; data_handling_log.md retrieval status; competitor gap lists (Omaze G-02; St. Jude G-01–G-04, G-07, G-10).

## Risks
- Several datasets may not separate property prizes or free-entry draws from lotteries generally.
- Registry and aggregator sites may restrict automated access; manual reading takes time.
- Named sources are candidates from general knowledge; each must be verified before citing.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Approved tools for public-source retrieval | HEARTH lead | Q-19 | Kickoff |
| Budget for paid datasets or survey panels; existing audiences | HEARTH lead | Q-22 | Kickoff |
| Interview permission and identity | HEARTH lead | Q-18 | Kickoff |
