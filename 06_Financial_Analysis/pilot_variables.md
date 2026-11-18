# Pilot Variables for Workstreams D and G (preparation)

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Date | 2026-11-16 |
| Purpose | Define the inputs the unit-economics workbook (WS-D) and pilot simulation (WS-G) will need, per candidate model (SRC-001 p.3) |
| Status | **Variable dictionary only. No HEARTH values, assumptions or forecasts.** Every value is `Unknown` until sourced and labeled (CLAUDE.md: no invented data; visible assumptions; no unexplained constants) |
| Models | **12** = commercial free-entry sweepstakes · **04** = charity-led raffle · **13** = skill competition · **INV** = fractional/tokenized investment |

**Competitor reference points** are verified statements from competitor documents (claim IDs). They are **context, not
HEARTH assumptions**, and come from other jurisdictions and business models.

## 1. Variable dictionary

| ID | Variable | Definition | Unit | Models | Value status | Source/owner to obtain | Competitor reference (not a HEARTH input) |
|---|---|---|---|---|---|---|---|
| **A. Property** | | | | | | | |
| V-001 | Property acquisition or commitment cost | Price or binding commitment to secure the property/prize | currency | all | Unknown | HEARTH (A-014); property data | Omaze Cotswolds prize stated £4m [E-C04-025] |
| V-002 | Property sourcing mode | Purchase / owner contribution / donation / seller equity listing | category | all | Unknown | HEARTH decision | St. Jude builder-donated time & materials [E-C06-004–006]; Lofty seller listings [E-C01-046] |
| V-003 | Holding costs before award/issuance | Insurance, taxes, maintenance, financing while held | currency / month | all | Unknown | Property data; insurer | — |
| V-004 | Due-diligence costs | Inspection, appraisal, title search | currency | all | Unknown | Vendors | Lofty: closing incl. inspection & appraisal $1,450 (one property) [E-C01-035] |
| V-005 | Transfer costs | Transfer taxes, conveyancing, recording | currency | all | Unknown | Counsel/title provider | Omaze pays stamp duty and approved costs [E-C04-028] |
| **B. Demand & participation** | | | | | | | |
| V-010 | Target audience size | Reachable eligible people in launch geography | people | all | Unknown | WS-A market brief | — |
| V-011 | Visitor-to-participant conversion | Share of visitors who enter/buy/invest | % | all | Unknown | WS-A interviews; benchmarks (labeled) | — |
| V-012 | Entries or tickets per participant | Average units bought | units | 12, 04, 13 | Unknown | Benchmarks | St. Jude reservation limit 50 per transaction [E-C06-009] |
| V-013 | Free-entry share | Share of entries via free route | % | 12 | Unknown | Counsel (rules) + benchmarks | Omaze free postal route [E-C04-012] (volume not disclosed) |
| V-014 | Investment per investor | Average amount invested | currency | INV | Unknown | Benchmarks | — |
| V-015 | Campaign duration | Sales/entry window | days | all | Unknown | HEARTH decision | — |
| V-016 | Maximum units available | Ticket cap or interests offered | units | 04, INV, (12) | Unknown | Counsel; property value | St. Jude ticket caps not found [G-02] |
| V-017 | Repeat participation / re-investment rate | Share of participants or investors who join a later campaign or add to a holding | % | all | Unknown | WS-A interviews/survey (H-011) | Omaze subscription product exists [E-C04-015] (take-up not disclosed) |
| **C. Acquisition** | | | | | | | |
| V-020 | Customer acquisition cost | Marketing cost per participant/investor | currency | all | Unknown | Channel tests; benchmarks | — |
| V-021 | Marketing budget per campaign | Total promotion spend | currency | all | Unknown | HEARTH (Q-04) | — |
| **D. Pricing & permitted fees** | | | | | | | |
| V-030 | Entry/ticket price | Price per paid entry or ticket (if permitted) | currency | 12, 04, 13 | Unknown | Counsel + HEARTH | Omaze bundles from £10 [E-C04-010]; St. Jude $100 [E-C06-008] |
| V-031 | Spend or purchase limits | Per-person caps | currency / units | model-dependent | Unknown | Counsel | Omaze £500/month (£250 card) [E-C04-011] |
| V-032 | Platform/service fee rate | HEARTH fee where permitted | % or currency | 04, INV, (12, 13) | Unknown | Counsel (A-008) | Lofty 2.5% buy / 3% sell; seller 3% [E-C01-029/031] |
| V-033 | Subscription price | Recurring entry product (if any) | currency / month | model-dependent | Unknown | Counsel | Omaze £15/month cash draw [E-C04-015] |
| **E. Sponsors & charity** | | | | | | | |
| V-040 | Sponsor cash contributions | Committed sponsorship | currency | all | Unknown | Partner discussions (Q-16) | — |
| V-041 | In-kind contributions | Donated property, materials, prizes (valued) | currency | 04, 12 | Unknown | Partner agreements | St. Jude in-kind builder/sponsor contributions [E-C06-003–007] (values undisclosed) |
| V-042 | Charity obligation | Fixed guaranteed amount and/or % of sales/proceeds | currency / % | 12, 04 | Unknown | HEARTH + counsel (R-023) | Omaze £1m guaranteed per draw [E-C04-017] |
| **F. Prize & winner costs** | | | | | | | |
| V-050 | Winner cost package | Transfer taxes, conveyancing, cash for running costs paid by operator | currency | 12, 13, (04) | Unknown | HEARTH decision; tax advice | Omaze £250k running-cost cash [E-C04-029] |
| V-051 | Tax withholding/reporting on prize | Operator obligations on award | currency | 12, 04, 13 | Unknown | Tax advisor (R-008, R-022) | St. Jude: winner pays home taxes before delivery [E-C06-015] |
| V-052 | Draw administration / judging cost | Independent administrator or judges | currency | 12, 04, 13 | Unknown | Vendors | Omaze independent scrutineer [E-C04-014] (cost undisclosed) |
| **G. Transaction costs** | | | | | | | |
| V-060 | Payment processing rate | Card/bank fees on collections | % + fixed | all | Unknown | Processor quotes (R-007) | — |
| V-061 | Identity/eligibility verification cost | Per-check vendor fee | currency / check | all | Unknown | Vendors (WS-F) | — |
| V-062 | Escrow/custody fees | Holding funds or title | currency / % | all | Unknown | Providers (R-011, R-017) | — |
| **H. Refunds & chargebacks** | | | | | | | |
| V-070 | Refund rate and triggers | Share refunded; cancellation rules | % | all | Unknown | Counsel (R-010) | Omaze no refunds after close (single read) [E-C04-037] |
| V-071 | Chargeback rate | Disputed payments | % | all | Unknown | Processor | — |
| **I. Legal & compliance** | | | | | | | |
| V-080 | Legal setup cost | Structuring, rules/offering documents | currency | all | Unknown | Counsel quotes | — |
| V-081 | Licences, registrations, bonds | Per jurisdiction | currency | 12, 04, 13, INV | Unknown | Counsel (R-021) | St. Jude state authority lines [E-C06-020–023] |
| V-082 | Ongoing compliance cost | Reporting, audits, regulator fees | currency / year | all | Unknown | Counsel | — |
| **J. Operations & technology** | | | | | | | |
| V-090 | Operating staff & support | People cost per campaign/month | currency | all | Unknown | HEARTH | — |
| V-091 | Platform build & run cost | Development, hosting, vendors | currency | all | Unknown | Engineering (labeled "for technical verification") | — |
| V-092 | Insurance | Liability, property, event insurance | currency / year | all | Unknown | Broker | — |
| **K. Investment-model specific** | | | | | | | |
| V-100 | Entity formation & admin | Per-property entity cost | currency | INV | Unknown | Counsel | Lofty LLC formation $650; admin $62.50/month (one property) [E-C01-035] |
| V-101 | Net rental yield | Net rent ÷ property value | % | INV | Unknown | Property data | Lofty self-reported 9.2% average (May 2026) [E-C01-070] — self-reported |
| V-102 | Property management fee | Manager's fee | % of rent | INV | Unknown | Managers | — |
| V-103 | Distribution cost/frequency | Cost per payout run | currency | INV | Unknown | Engineering/processor | — |
| **L. Funding & timing** | | | | | | | |
| V-110 | Funding exposure (peak) | Maximum cash/commitment outstanding before receipts cover obligations | currency | all | Unknown (derived) | WS-D model | — |
| V-111 | Time from commitment to first receipts | Lag in cash-flow timeline | days | all | Unknown | Plan + counsel | — |
| V-112 | Time from close to award/transfer | Lag to title transfer | days | 12, 04, 13 | Unknown | Title provider | Omaze reasonable efforts within 90 days [E-C04-026] |
| V-113 | Founder funding limit | Maximum exposure HEARTH accepts | currency | all | Unknown | Founders (Q-21) | — |

*V-017 added 2026-11-17 from Workstream A; customer-evidence links for all demand variables: `../02_Market_Research/market_opportunity_framework.md` §6.*

## 2. Draft calculation structure (for WS-D build — formulas only, no values)
*Draft for verification; final formulas are built in the editable workbook.*

- **Gross receipts** (12/04/13) = V-010 × V-011 × V-012 × V-030 × (1 − V-013) + V-040
- **Prize & property obligations** = V-001 + V-003 + V-004 + V-005 + V-050 + V-051 (operator share) + V-052
- **Charity obligation** = max(fixed amount, % × gross receipts) per V-042 terms
- **Variable costs** = receipts × (V-060 + V-070 + V-071) + participants × V-061
- **Fixed costs** = V-021 + V-080 + V-081 + V-082 + V-090 + V-091 + V-092
- **Net position** = gross receipts − prize/property obligations − charity obligation − variable costs − fixed costs
- **Breakeven participation** = units at which net position = 0 (solved per scenario)
- **Peak funding exposure (V-110)** = max over the cash-flow timeline of cumulative outflows − cumulative inflows
- **INV**: platform revenue = volume traded × V-032; investor yield after fees = V-101 − fees; HEARTH exposure includes any unsold-interest inventory

## 3. Scenarios and stress tests for WS-G (SRC-001 p.3)
Base / upside / downside cases, each with documented inputs. Stress tests named in the memo: insufficient demand,
delayed settlement, payment rejection, title issues, sponsor/funding gaps, unexpected legal/operating costs. Add per-model:
free-entry share spike (12), licence delay (04), judging dispute (13), payout suspension (INV).

## 4. Data rules
- No number enters the workbook without a source ID or an `Estimate`/`Assumption` label, method and owner.
- Competitor references are never used as HEARTH inputs without an explicit, labeled adjustment.
- Prize/sweepstakes and investment figures stay in separate scenario sets (no combined market or performance claims).

## Recommendation
Ask HEARTH for the inputs it owns first (budget and funding limit, geography, property assumptions — Q-02, Q-04, Q-21); they
determine which other variables matter.

## Evidence
SRC-001 p.3 (WS-D/WS-G scope and cost categories); competitor claim IDs as cited.

## Risks
Competitor reference points come from other jurisdictions and models and could anchor estimates if misused.

## Open questions
Which variables HEARTH already has data for (Q-03, Q-04); permitted fee types per path (A-008; counsel).
