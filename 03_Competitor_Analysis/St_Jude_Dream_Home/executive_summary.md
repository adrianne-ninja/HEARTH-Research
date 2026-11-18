# St. Jude Dream Home Giveaway (C-06) — Executive Summary

> **Correction 2026-11-16 (T-027):** demand-risk wording now separates *documented commitments* from *assumptions*; spend caps, early-entry prizes, subscriptions and winner-selection features reclassified as model-dependent; an unsupported statement about Lofty never purchasing properties removed. Conflicts and gaps unchanged.

*Charity-led raffle comparable · Pathway C · researched 2026-11-16 from public sources · no legal conclusions; no HEARTH
model implied.* Details: `evidence_log.md` (`E-C06-###`). Evidence key: **[F]** St. Jude FAQ/hub (binding-style program
statements) · **[M]** market page · **[P]** press · **[UV]** unverified.

**Scope.** National program (SJ-NAT) plus three campaigns in different states: **Atlanta, GA 2026** (completed),
**Louisville, KY 2026** (completed), **Central Valley, CA 2027** (upcoming). California is included because evidence was
available; this does not imply any HEARTH launch market. **The program's general and campaign terms were not usable**
(one copy was read from a robots-disallowed path and quarantined), so ownership, under-sale and refund rules are open.

## The 12 business questions

| # | Question | Answer | Strength |
|---|---|---|---|
| 1 | Who operates the platform? | Each giveaway "is conducted by and benefits ALSAC/St. Jude Children's Research Hospital"; "more than 40 home giveaways" nationally | [M]/[F] |
| 2 | Who owns and provides the property? | Local builders donate "time and materials" (Atlanta: The Providence Group; Louisville: Fischer Homes; Central Valley: De Young Properties); national and multi-market sponsors donate products. **Who owns the land/house before the drawing is not stated in usable sources** | [M]; ownership = **gap (Critical)** |
| 3 | Target customer? | U.S. residents 18+ (or age of majority) buying $100 raffle tickets in a local market; state-specific eligibility | [F] |
| 4 | What does the customer receive? | A raffle ticket: a chance at the house and at tiered extra prizes depending on purchase date (e.g., vehicle, gift cards, golf cart); the ticket price is not tax-deductible per St. Jude | [F]/[P] |
| 5 | Who pays, and for what? | Ticket buyers pay $100 per ticket (reservations up to 50 per transaction; "otherwise there is no limit"). Builders and sponsors contribute in kind. The **winner pays the taxes on the home before delivery** | [F]/[M] |
| 6 | How does the operator generate income? | Nonprofit fundraising: "All of the proceeds go directly to St. Jude". No commercial operator income identified; campaign costs and net proceeds are **not disclosed** | [F]; economics = **gap (High)** |
| 7 | How are property/prize expenses funded? | In-kind donations are documented (builder time/materials, sponsor products, local prize providers). Their share of total cost, land and any cash costs are undisclosed | [M]/[F]; rest unknown |
| 8 | Who bears the loss if participation is low? | **Not stated.** FAQ: "If fewer tickets are sold, the chances of winning improve" — implying the drawing proceeds (`Inferred`). Atlanta 2026 extended its all-prizes deadline ("something new for this year") | [F] + Inferred; [P] |
| 9 | Winner selection, verification, award | Winners announced by name in a televised giveaway; method and verification rules are in unusable terms; winner must pay home taxes on acceptance before delivery | [F]; rest = gap |
| 10 | Major regulatory/operational dependencies | State-by-state raffle authority shown on market pages (GA statement; KY licence #ORG0001624; CA #CA-R0061; TN and VA references); no online reservation in California; reservations ≠ sale; builder and media partners per market | [M]; meaning → counsel (R-021) |
| 11 | Reusable features | See below | Hypothesis |
| 12 | Model-specific features | Local raffle licences, purchase-date prize tiers, televised draw, in-kind builder model, charity-only proceeds | Hypothesis |

## Money flow (as described; dashed = undisclosed)

```mermaid
flowchart LR
  B[Ticket buyer] -- "$100 ticket (online/phone reservation; mail; not online in CA)" --> S[ALSAC/St. Jude]
  BL[Local builder] -- "donated time and materials" --> H[(Dream Home)]
  SP[National / local sponsors] -- "donated products & extra prizes" --> H
  L[Land / lot] -. "owner and cost undisclosed" .-> H
  S -. "campaign costs (marketing, land?, admin) undisclosed" .-> X[Costs]
  S -- "proceeds 'go directly to St. Jude'" --> M[St. Jude mission]
  H -- "awarded at televised giveaway" --> W[Winner]
  W -- "pays taxes on the home before delivery" --> T[Tax authorities]
```

Money categories kept separate: **commercial operator income** (none identified) · **nonprofit proceeds** (all proceeds to
St. Jude, amount undisclosed) · **sponsor contributions** (in-kind: builder, products, extra prizes) · **prize expenses**
(land and any cash costs undisclosed; winner bears home taxes).

## Top conflicts and gaps
- **CF-01 High:** online "reservation" vs. "reservations do not constitute the sale of a ticket" — how payment completes is unclear.
- **G-01 Critical:** who owns land/house before the drawing. **G-02 Critical:** ticket caps, minimums, under-sale outcome.
  **G-03 High:** refunds. **G-04 High:** campaign economics. **G-06/G-07 High:** market terms; reservation-to-sale flow.
- **Fastest fix:** the researcher reads the general and campaign terms manually in a browser.

## Conditional implications for HEARTH (hypotheses — not recommendations)

| St. Jude feature | Relevant HEARTH path | Reusable? | Dependency |
|---|---|---|---|
| Charity as conducting entity and sole beneficiary; partners donate in kind | OM-02 (Model 04) | Model-specific | A charity partner willing to conduct; state raffle authority per market (R-021) |
| Builder-donated house reduces cash prize exposure | OM-02; partly OM-01 (sponsor-funded prize) | Pattern reusable | Builder/sponsor agreements; title holding pre-award (R-022) |
| Purchase-date (early-entry) prize tiers | OM-01, OM-02 | **Model-dependent** | Counsel on prize-promotion rules (R-020/R-021) |
| Market-by-market licences shown on each page | OM-02 | Model-specific | Licence feasibility per state (R-021) |
| Channel restrictions by state (no online in CA; reservation vs. sale) | OM-02 | Model-specific | Payment-flow design and counsel (R-007, R-021) |
| Winner pays taxes before delivery | All prize paths | Design choice to evaluate vs. Omaze's cost package | Tax advice (R-008, R-022) |
| Televised, named winner announcement | Prize paths only | **Model-dependent** | Privacy/publicity consent; draw rules |

**Lesson for HEARTH (hypothesis):** a charity-led raffle can draw on in-kind builder and sponsor contributions, but the
evidence does **not** show that donors bear shortfall risk, and it ties the model to a charity's licences, local partners and
state rules — operational dependencies HEARTH would not control.

## Evidence statistics
32 claims · labels: Verified from primary source 30, Inferred 1, Needs verification 1 · levels: SS 30, AN 1, UV 1 (no
registry or 990 record retrieved) · 22 material quotes confirmed on a second independent read · 11 source records (5 St.
Jude pages + 1 page group + legal page, 1 press, 1 unverified search set, 1 quarantined, 1 method) · conflicts 3 (High 1,
Low 2) · gaps 11 (Critical 2, High 4, Medium 3, Low 2). **Confidence: High for program-level FAQ statements; Low for
ownership, under-sale, refunds and economics.**
