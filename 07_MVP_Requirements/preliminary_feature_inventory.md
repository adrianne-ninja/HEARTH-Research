# Preliminary Feature Inventory (Workstream E, model-agnostic draft)

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Date | 2026-11-17 |
| Memo basis | §04 feature discovery framework: "a research checklist, not a preapproved build list" (SRC-001 p.4); separate model-agnostic from model-dependent features (p.3 E) |
| Status | **Inventory for investigation — not an MVP PRD.** No feature is approved, prioritised for build or estimated. No user stories or acceptance criteria yet (Week 3). No legal conclusions: "requires validation" means a question for counsel or engineering |
| Inputs | Memo module table (p.4); competitor evidence (claim IDs = what a competitor does, not what HEARTH may do); `04_Operating_Models/preliminary_model_comparison.md` |

**Memo disposition** is quoted from SRC-001 p.4 where the memo gives one: *Investigate for MVP* · *Model-dependent* ·
*Model-dependent; critical* · *MVP minimum + later* · *Defer pending model validation*.
**Manual-pilot option** shows whether a limited pilot could run the capability by hand or through a vendor first (Q-14) — a hypothesis.
Models: **12** sweepstakes · **04** charity raffle · **13** skill competition · **INV** fractional investment.

## A. Common capabilities to investigate across models

| ID | Capability | Users | Purpose | Memo disposition | Competitor evidence | Manual-pilot option (H) | Validation |
|---|---|---|---|---|---|---|---|
| F-001 | Account creation and consent capture | Participants / investors | Register users; record consent to rules/terms and privacy | Investigate for MVP | Age-of-majority terms [E-C01-006] | Vendor forms + manual records | Legal (R-014) |
| F-002 | Eligibility checks: age, residence, location | Participants / investors | Enforce who may take part | Investigate for MVP | 18+ and UK residence [E-C04-009]; 18+ and U.S. resident [E-C06-012] | Self-declaration + manual checks | Legal (R-001) |
| F-003 | Identity verification / KYC-AML (level per path) | Participants, investors, winners | Fraud prevention; required checks | Investigate for MVP | Lofty KYC thresholds and vendor [E-C01-008, E-C01-010]; data collected [E-C01-009] | Third-party vendor | Legal (R-013) + Tech |
| F-004 | Property intake and validation: ownership proof, title/lien review, valuation, inspection, marketing authorisation | Owners / admins | Secure a verified property before any offer | Investigate for MVP | Lofty background check, inspection, appraisal [E-C01-046]; due-diligence files [E-C01-059] | Title company + manual checklist | Legal (R-004, R-009) |
| F-005 | Property listing and disclosures (property details, terms, risks, costs, odds where relevant) | Public / participants | Inform before commitment | Investigate for MVP | Odds depend on entries [E-C04-036, E-C06-016]; loss disclaimers [E-C01-074] | Static pages | Legal (R-006, R-018) |
| F-006 | Rules / terms publication and version control | Public / admins | Keep binding text traceable over time | Investigate for MVP (listings & disclosures) | Omaze alteration and substitution clauses [E-C04-022/023] | Document control | Legal (R-006) |
| F-007 | Title and handoff workflow: verification, signatures, closing, taxes, delivery milestones, disputes | Agents / owners / recipients | Complete transfer to winner or entity | Investigate for MVP | Direct transfer to winner within 90 days [E-C04-026]; winner pays taxes before delivery [E-C06-015] | Title/escrow provider runs closing | Legal (R-009, R-022) |
| F-008 | Admin console: case statuses, rule enforcement, alerts | HEARTH team | Run operations with control | Investigate for MVP | — | Spreadsheet + checklists | Tech |
| F-009 | Audit evidence and activity logs | HEARTH team / auditors | Traceability for disputes and regulators | Investigate for MVP | — | Log exports from vendors | Tech + Legal (retention) |
| F-010 | Support tickets and complaints handling | Users / HEARTH team | Resolve issues; escalation path | Investigate for MVP (admin) | Complaints escalation to regulator [E-C04-042] | Shared inbox | Legal (consumer protection) |
| F-011 | Transactional communications (confirmations, status, results) | All users | Keep users informed | — (cross-module) | Notifications and update channels [E-C01-057] | Email tool | Tech |
| F-012 | Reporting and analytics: funnel, spending, obligations, property outcomes, compliance exports | HEARTH team | Monitor pilot; feed WS-G | MVP minimum + later | — | Manual reports | Tech |
| F-013 | Privacy and data-protection controls (retention, access, deletion) | All | Protect personal data | — (cross-module) | Identity data scope [E-C01-009] | Vendor defaults + policy | Legal (R-014) |

## B. Model-dependent capabilities

| ID | Capability | Models | Memo disposition | Competitor evidence | Manual-pilot option (H) | Validation |
|---|---|---|---|---|---|---|
| F-020 | Paid entry purchase flow (only if permitted) | 12, 13 | Model-dependent | Omaze bundles [E-C04-010] | Hosted checkout | Legal (R-002, R-020, R-024) |
| F-021 | Free-entry route intake, equal treatment | 12 | Model-dependent | Postal route, equal treatment, scrutineer [E-C04-012–014] | Third-party administrator | Legal (R-002) |
| F-022 | Ticket reservation/sale under per-state rules and channel limits | 04 | Model-dependent | 50-ticket transaction limit; no online in CA; reservation ≠ sale [E-C06-009–011] | Charity's existing ticketing | Legal (R-021) |
| F-023 | Spend or purchase limits | 12, 04, 13 | Model-dependent | Omaze monthly cap [E-C04-011]; St. Jude per-transaction limit [E-C06-009] | Configured in checkout | Legal |
| F-024 | Subscriptions / recurring entries | 12 | Model-dependent | Omaze subscription [E-C04-015] | Not in pilot (H) | Legal |
| F-025 | Early-entry prize tiers | 12, 04 | Model-dependent | St. Jude deadlines (press) [E-C06-026/027] | Not in pilot (H) | Legal |
| F-026 | Draw execution via independent administrator or audited random process | 12, 04 | Model-dependent; critical (winner handling) | Scrutineer; software RNG [E-C04-014, E-C04-033] | Third-party draw administrator | Legal (R-006) + Tech |
| F-027 | Skill submission intake, judging workflow, scoring, appeals | 13 | Model-dependent; critical ("draw/skill validation") | None researched | Manual judging by independent panel | Legal (R-024) |
| F-028 | Winner verification and prize claim | 12, 04, 13 | Model-dependent; critical | Verification, 96-hour response, publicity [E-C04-034] | Manual | Legal |
| F-029 | Winner cost and tax handling (package, withholding/reporting) | 12, 04, 13 | Model-dependent; critical | Omaze pays stamp duty + £250k running costs [E-C04-028/029]; St. Jude winner pays [E-C06-015] | Tax adviser + manual | Legal/tax (R-008) |
| F-030 | Public winner announcement | 12, 04, 13 | Model-dependent | Televised announcement [E-C06-018] | Manual | Legal (privacy) |
| F-031 | Charity partner reporting and proceeds allocation | 04 (optional 12) | Model-dependent | £1m guarantee [E-C04-017]; "all proceeds" [E-C06-019] | Manual statements | Legal (R-023, R-025) |
| F-032 | Sponsor management and in-kind tracking | 12, 04, 13 | — | Sponsor lists [E-C06-007] | Spreadsheet | — |
| F-033 | Payment collection, funds holding (escrow/custody), settlement, reconciliation, chargebacks | All | **Model-dependent; critical** | Stripe/PayPal [E-C01-040, E-C04-038]; Lofty custody conflict (CF-03) | Licensed processor + escrow provider | Legal (R-007, R-011, R-017) + Tech |
| F-034 | Refunds and cancellation | All | **Model-dependent; critical** | No refunds after close; 14-day cooling-off [E-C04-037]; St. Jude refunds unknown (G-03) | Manual via processor | Legal (R-010) |
| F-035 | Investor onboarding and eligibility/suitability checks | INV | Model-dependent | Lofty accepts U.S. and international investors [E-C01-007] | Vendor + manual review | Legal (R-015) |
| F-036 | Investment subscription flow and ownership register (conventional records) | INV | Model-dependent; critical | Per-property LLC membership [E-C01-013/014] | Transfer-agent-style register / spreadsheet | Legal (R-015) |
| F-037 | Distributions / payouts | INV | Model-dependent; critical | Daily rent claims [E-C01-042]; treasury transfers [E-C01-043] | Periodic manual payouts | Legal + Tech |
| F-038 | Investor reporting and tax forms | INV | Model-dependent | 1099-DIV / W-8BEN [E-C01-061] | Accountant | Legal/tax (R-008) |
| F-039 | Governance / voting | INV | Model-dependent | Motion-and-vote process [E-C01-052/053] | Email votes | Legal |
| F-040 | Property-management oversight and related-party disclosure | INV | Model-dependent | Related-party manager; deferred fees [E-C01-047/048] | Manual | Legal (R-019) |

## C. Features to defer

| ID | Feature | Why defer | Memo / evidence |
|---|---|---|---|
| F-050 | Secondary marketplace (transfers, liquidity, price discovery, matching) | Memo: "Defer pending model validation" | SRC-001 p.4; Lofty "24/7 exchange" framing conflicts with its terms (CF-04) |
| F-051 | Token/NFT issuance and on-chain ownership records | Memo flags blockchain/token requirements as conditional; not needed for a pilot (H) | SRC-001 p.3 F; Lofty token layer [E-C01-016–020]; token–OA mismatch (CF-11, CF-20) |
| F-052 | Platform-issued dollar token / in-app balances | Custody questions | Lofty USDL [E-C01-037/038]; CF-03; R-017 |
| F-053 | Crypto deposits and wallet integration | Not needed for a pilot (H); adds custody/AML scope | [E-C01-040] |
| F-054 | On-chain audit trail | Conditional per memo | SRC-001 p.3 F |
| F-055 | Automated market making / liquidity | Depends on F-050 | [E-C01-030] |
| F-056 | Lending products | Outside pilot scope | [E-C01-045] |
| F-057 | Native mobile apps | Web-first hypothesis for a pilot (H) | Lofty iOS app [E-C01-011] |
| F-058 | Promotional rewards / referral bonuses | Needs legal review; acquisition evidence first | [E-C01-044] |
| F-059 | Multi-jurisdiction configuration | Pilot is one jurisdiction (H; R-026) | — |

## D. Features requiring legal or technical validation before any build

| Validation needed | Features | Question IDs | Why |
|---|---|---|---|
| **Legal — which path is workable at all** | F-020, F-021, F-022, F-026, F-027, F-035, F-036 | R-002, R-003, R-015, R-020, R-021, R-024 | Define what the customer may obtain and how they take part |
| **Legal — money and title** | F-033, F-034, F-007, F-029 | R-007, R-009, R-010, R-011, R-017, R-022, R-008 | Who holds funds and title; refunds; taxes (memo: "model-dependent; critical") |
| **Legal — disclosures and rules** | F-005, F-006, F-031, F-040 | R-006, R-018, R-019, R-023 | Binding text and marketing claims |
| **Legal — identity and data** | F-001, F-002, F-003, F-013 | R-001, R-013, R-014 | Eligibility, KYC level, privacy |
| **Technical** (engineering, after Q-03) | F-003, F-008, F-009, F-026, F-033, F-036, F-037 | A-004; WS-F | Build vs. buy; reuse of HEARTH/RWA assets; integrations |

The memo says to recommend "features that should not be built before legal approval" (p.3). Draft view: **everything
in section B and the legal rows of section D.** To be confirmed in the PRD.

## Recommendation
- **Week 3 user flows:** start from section A. Most of it can run manually or through vendors in a pilot.
- **Section B:** keep it as path-specific options until counsel answers the "workable at all" questions.
- **Section C:** do not scope it.

## Evidence
SRC-001 pp.3–4; competitor claim IDs as cited (C-01, C-04, C-06 evidence logs).

## Risks
- Competitor features reflect their jurisdictions and models. Copying them could import obligations HEARTH does not
  need, or miss ones it does.
- The feature list will change once a path is chosen.

## Open questions
- Q-03: existing assets and stack.
- Q-14: appetite for a manual pilot.
- Q-01: path priorities.
- Counsel questions as listed in section D.
