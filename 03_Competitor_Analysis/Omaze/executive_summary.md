# Omaze (C-04) — Executive Summary

> **Correction 2026-11-16 (T-027):** demand-risk wording now separates *documented commitments* from *assumptions*; spend caps, early-entry prizes, subscriptions and winner-selection features reclassified as model-dependent; an unsupported statement about Lofty never purchasing properties removed. Conflicts and gaps unchanged.

*Real-estate prize comparable · Pathway B · researched 2026-11-16 from public sources · no legal conclusions; no HEARTH
model implied.* Details: `evidence_log.md` (`E-C04-###`). Evidence key: **[IR]** registry record · **[R]** Omaze's
binding rules/terms · **[O]** Omaze FAQ/marketing · **[UV]** press/search only, unverified.

**Scope.** Findings describe **Omaze UK Limited's current house draws (Great Britain, 2026)** unless stated. The U.S.
model is historical (U.S. rules pages now return 404) and Germany was identified but not researched. Units are never merged.

## The 12 business questions

| # | Question | Answer (Great Britain, 2026) | Strength |
|---|---|---|---|
| 1 | Who operates the platform? | **Omaze UK Limited** (company 12056935, Altrincham), promoter of all UK draws; registered with the Fundraising Regulator as a **non-charity**. Copyright lines name Omaze, Inc. (group structure unclear) | [R] + [IR] |
| 2 | Who owns and provides the property? | Omaze transfers the house "directly to the winner" and pays stamp duty. **Who buys and holds the house before transfer is not stated.** The UK register lists an overseas entity "Omaze Properties LLC" — a lead only | [R]; holder = **gap (Critical)** |
| 3 | Target customer? | UK residents 18+, buying entries from £10 (bundles) or subscribing (£15/month for a cash draw) | [R]/[O] |
| 4 | What does the customer receive? | Entries into a **prize draw** (Omaze's own term: "not a charity raffle… or lottery"); equal-chance free postal route. The winner receives the house (Cotswolds: £4m, furnished) plus £250,000 for running costs in instalments | [R] |
| 5 | Who pays, and for what? | Entrants pay entry fees (spend cap £500/month, £250 by credit card). Free postal entries pay nothing. Winner pays taxes/costs of ownership beyond those Omaze covers | [R] |
| 6 | How does Omaze earn income? | Retains entry and subscription revenue after prize, charity and operating costs. **No margin or revenue disclosed in sources read**; filed full accounts (to 31 Dec 2025) not yet reviewed | [IR] filing exists; figures = **gap (High)** |
| 7 | How are prize and property expenses funded? | By Omaze from entry revenue (inferred from structure); Omaze commits to stamp duty, approved transfer costs, £250k running-cost payment and a **£1,000,000 guaranteed charity donation** per draw | [R]; funding source `Inferred` |
| 8 | Who bears the loss if participation is low? | **Documented commitment, not demonstrated exposure:** rules promise a "guaranteed winner for all Omaze draws" and the £1m donation "no matter what happens", while reserving rights to extend, withdraw, alter, suspend or substitute the prize (CF-01 — counsel question). No evidence of actual losses absorbed | [R] — **Critical conflict** |
| 9 | Winner selection, verification, award | "Verifiably random" software draw; independent scrutineer for postal entries; verification; 96-hour response; title transfer with reasonable efforts within 90 days; mandatory reasonable publicity | [R] |
| 10 | Major regulatory/operational dependencies | Self-characterized as a prize draw with a free postal route; Fundraising Regulator registration; ASA referenced; property acquisition and conveyancing; payment platform (Shopify, PayPal); charity partner contracts. Terms of Use prohibit robotic access | [R]/[IR]; legal meaning → counsel (R-020) |
| 11 | Reusable features for HEARTH | See conditional implications below | Hypothesis |
| 12 | Model-specific features | Prize-draw mechanics (paid + free entry, guaranteed winner, prize substitution), monthly subscription draws, running-cost cash top-up | Hypothesis |

## Money flow (Great Britain, as described; dashed = undisclosed)

```mermaid
flowchart LR
  E[Paid entrant] -- "entry fees / subscriptions (Shopify; PayPal)" --> O[Omaze UK Limited]
  P[Postal entrant] -- "free entry (independent scrutineer)" --> O
  O -- "£1,000,000 guaranteed donation per draw" --> C[Charity partner]
  O -. "acquires house (holder before transfer undisclosed)" .-> H[(Prize house)]
  H -- "title transferred directly" --> W[Winner]
  O -- "stamp duty + approved transfer costs + £250k running-cost instalments" --> W
  O -. "operating costs, marketing, margin (undisclosed)" .-> X[Retained by operator]
```

Money categories kept separate: **operator income** (undisclosed) · **charity proceeds** (£1m guaranteed; 17% of sales
reported by press only — UV) · **sponsor contributions** (none identified) · **prize expenses** (house, furnishings, stamp
duty, transfer costs, £250k running-cost payment).

## Top conflicts and gaps
- **CF-01 Critical:** prize/charity guarantees vs. right to alter, withdraw or substitute.
- **CF-03 High:** 17% of sales (press) vs. £1m-only guarantee (current rules). **CF-06 High:** two different charities named for the same draw.
- **G-01 Critical:** who holds the house before transfer. **G-02 High:** income and costs (filed accounts unread).
  **G-06 High:** voluntary code reportedly barring cancellation for low participation (summary only). **G-10 High:** sourcing.

## Conditional implications for HEARTH (hypotheses — not recommendations)

| Omaze feature | Relevant HEARTH path | Reusable? | Dependency before HEARTH could consider it |
|---|---|---|---|
| Guaranteed winner + fixed guaranteed charity amount, disclosed up front | OM-01 (Model 12); OM-02 if charity-led | Pattern reusable | Who funds the guarantee if demand is low (WS-D); counsel on guarantees vs. cancellation rights (R-020) |
| Free postal entry with equal chance, processed by an independent scrutineer | OM-01 | Model-specific | Counsel on free-entry requirements in target jurisdictions (R-002) |
| Spend caps per month (lower for credit cards) | OM-01, OM-02 | **Model-dependent** | Counsel; payment-processor policy (R-007) |
| Winner cost package (stamp duty/transfer taxes, conveyancing, running-cost cash) | All prize paths | Reusable design idea | Tax treatment per jurisdiction (R-008, R-022) |
| Title transfer "directly to the winner" within a target period | All prize paths | Reusable process requirement | Title/escrow partner; who holds title pre-award (R-009, R-022) |
| Monthly subscription draws | OM-01 | Model-specific | Subscription consumer law; payment acceptance |
| Charity named per draw and in all entry routes | OM-01, OM-02 | Reusable — but keep consistent (CF-06) | Disclosure rules (R-023) |

**Lesson for HEARTH (hypothesis):** Omaze's rules place prize and charity guarantees on the commercial operator; whether
and how that exposure materializes is not demonstrated. Any HEARTH prize path needs that exposure modelled before launch.

## Evidence statistics
43 claims · labels: Verified from primary source 38, Inferred 1, Needs verification 4 · levels: IR 3, IC 1, SS 36, AN 1,
UV 2 · 16 material quotes confirmed on a second independent read · 13 sources (8 Omaze pages, 2 registries, 2 unverified
summaries, 1 method) · conflicts 7 (Critical 1, High 2, Medium 3, Low 1) · gaps 11 (Critical 1, High 3, Medium 4, Low 3).
**Confidence: Medium-High for what the current UK rules say; Low for Omaze's economics and property holding.**
