# Final Preliminary Competitor Synthesis — 8 Organizations + 2 Case Studies

*Updated 2026-11-17 after Batch 4; wording corrected in the Week 1 consistency review (Omaze sourcing, RealT failure type, Arrived exposure, blockchain). Supersedes the Batch 3 version. `comparison_C01_C04_C06.md` stays as the Batch 1
record; pair comparisons are in `comparison_C01_C02.md` and `comparison_C04_C05.md`, and Arrived vs. Lofty vs. RealT
is in `Arrived/executive_summary.md`. No legal conclusions; no HEARTH model preferred.*

**Tags:**
- **[F]** competitor fact from its own binding or official documents, or a regulator record.
- **[S]** source statement: press, trade or third-party reporting, or a self-reported claim, not independently checked.
- **[I]** analyst inference.
- **[H]** HEARTH hypothesis.

Claim IDs are in each `evidence_log.md`.

**Jurisdictions are never merged:**
- Omaze: Great Britain.
- Rafflebox: Canada.
- C-08: Alberta, Canada.
- C-07: Maine, U.S.
- HGTV, St. Jude, Lofty, RealT, Propy and Arrived: U.S.
- RealT's investors are non-U.S. only.

## 0. Counts (kept separate)

| Category | Count | Members |
|---|---|---|
| **Qualifying organizations** | **8** | C-01 Lofty · C-02 RealT · C-03 Propy · C-04 Omaze · C-05 HGTV Dream Home · C-06 St. Jude Dream Home · C-09 Arrived · C-10 Rafflebox |
| Individual competition case studies | 2 | C-07 Maine inn essay contest (2015) · C-08 Alberta essay contest (2019) |
| Researched but **not counted** | 1 | C-11 Raffall (primary documents unreadable; review-site evidence only) |

**The memo's minimum of 8 organizations is met (8)**, without counting the case studies. All profiles are preliminary,
with gaps open.

By group:
- Investment: Lofty, RealT, Arrived.
- Transaction/title infrastructure: Propy.
- Commercial prize: Omaze, HGTV.
- Charity raffle: St. Jude (operator) and Rafflebox (service provider).
- Skill: the two case studies only.

## 1. Matrix — economics

| Org | Value proposition | Revenue mechanism | Property ownership / sourcing | Upfront capital | Demand risk |
|---|---|---|---|---|---|
| C-01 Lofty | $50 rental-income interests [F] | Trading fees 2.5%/3%; seller 3% [F] | Seller lists equity, keeps ≥10%; per-property LLC [F] | Platform; whether Lofty holds inventory not established [I] | Unsold equity stays with seller [I]; investors bear value risk [F] |
| C-02 RealT | Non-U.S. investors, $50 tokens [S] | Unknown | RealT contracts, sells tokens, deeds disputed [S] | Purchase deposits before title [S] | Investors exposed to failed closings; payouts stopped in 2026 [S][I] |
| C-09 Arrived | $100 Reg A shares in single rentals [F/S] | Management and related services (2022); fee schedule unread [S] | **Arrived buys**; one property per series [F/S] | Arrived acquires homes; a $100m credit facility existed in 2022 [S]; funding before series sell is inferred [I] | Unsold-series handling unread (G-02); operator exposure inferred [I] |
| C-03 Propy | Digital closings, licensed title/escrow [S] | Title/escrow fees + software [I] | Not an owner; records deeds [S] | Acquiring title firms ($100m facility) [S] | Transaction volume [I] |
| C-04 Omaze | Chance at a £4m house + £250k [F] | Paid entries/subscriptions [F] | Operator provides; how acquired and pre-transfer holder unknown (G-01, G-10) | Prize house and £1m charity amount committed in the rules [F]; when and how the house is funded unknown | **Operator commits regardless of sales** [F]; losses not demonstrated |
| C-05 HGTV | Free chance at a designer home + $100k [F] | None from entrants; media/sponsor value [I] | Builder + brand sponsors; holder unknown [F/gap] | Home announced as newly built before entries opened [F]; who funded it unknown | None on entries; prize = marketing cost [I] |
| C-06 St. Jude | $100 raffle ticket for a charity [F] | Ticket proceeds to the charity [F] | Builders donate time/materials; ownership unknown [F/gap] | In-kind; cash costs undisclosed [F] | Under-sale rules unknown [gap] |
| C-10 Rafflebox | Licensed raffle software for charities [F] | **Subscription + post-raffle fees** [F] | Charity supplies prizes [F] | Platform + supplier registrations [I] | Charity's; Rafflebox has no prize exposure [I] |
| C-07 Maine (case) | Win an inn for a $125 essay [S] | Entry fees to owner [S] | Owner's property [I] | None beyond the property [I] | Owner's; no threshold found [S] |
| C-08 Alberta (case) | Win a $1.3m home for a $19 essay [S] | Entry fees to owner [S] | Owner's property [I] | None beyond the property [I] | **60,000-entrant threshold missed; refunded** [S] |

## 2. Matrix — operations

| Org | Customer money handling | Operational complexity | Technology | MVP capabilities (F-IDs) | Critical unresolved dependencies |
|---|---|---|---|---|---|
| C-01 Lofty | Card/bank → platform dollar token; custody conflict (CF-03) [F] | High (investor operations, governance) | KYC, payments, chain assets, marketplace | F-003, F-035–F-040 | Custody; what investors hold |
| C-02 RealT | Crypto; rent → managers → payouts; court escrow [S] | Very high (hundreds of properties, 165 entities) | Tokens, wallets | F-033, F-036, F-037, F-040 | Own documents unread; wind-down rights |
| C-09 Arrived | Reg A offerings; redemption → secondary market [F/S] | High (acquisition, management, state filings) | Conventional records; no chain found | F-003, F-035–F-039; F-050 later | Offering circulars; fees; unsold series |
| C-03 Propy | Licensed escrow; fiat + crypto [S] | Medium–high (licences, acquisitions) | Closing workflow, AI agent, on-chain record | F-007, F-033, F-008/F-009 as provider | Fees; legal status of the on-chain record |
| C-04 Omaze | Shopify/PayPal; no refunds after close [F] | High | E-commerce, free-entry intake, scrutineer | F-020, F-021, F-026, F-029, F-031 | Pre-transfer holder; economics |
| C-05 HGTV | None from entrants [F] | Medium | Entry forms, eligibility | F-001, F-002, F-026, F-028, F-029, F-032 | Official rules; title mechanics |
| C-06 St. Jude | Ticket sales by state rules [F] | High (per-state licences) | Reservations, televised draw | F-022, F-026, F-031, F-032 | Ownership; under-sale; refunds |
| C-10 Rafflebox | **Charity's own Stripe/bank account; platform cannot access** [F] | Medium (multi-jurisdiction supplier registrations) | SaaS, certified RNG, POS/QR | F-022, F-026, F-033, F-008/F-009 | Fees; under-sale/refund rules (charity's) |
| C-07 / C-08 (cases) | Fees to owner; refunds on failure [S] | Low | Mail/online | F-027, F-033, F-034 | Rules; entry counts; transfer |

## 3. Synthesis

### 3.1 Common business models [I]
1. **Fractional investment: operator acquires** (Arrived, RealT) **or seller lists** (Lofty).
2. **Commercial prize: entry-funded** (Omaze) **or sponsor/media-funded** (HGTV).
3. **Charity raffle: charity operates** (St. Jude) **or charity runs it on a supplier's platform** (Rafflebox).
4. **Owner-run paid skill contest** (C-07/C-08). These are one-off, with no organization-run example found.
5. **Transaction infrastructure** (Propy). This serves all of the above rather than competing with them.

### 3.2 Capital-intensive vs. potentially asset-light [I] (analyst classification on incomplete evidence)

| Capital-intensive (property or prize risk on the operator) | Mixed | Potentially asset-light (no property or ticket-money exposure) |
|---|---|---|
| Omaze (prize + guaranteed charity amount committed; acquisition method unknown); HGTV (house provided before entry, funding unknown); Arrived and RealT (acquire-then-sell, as reported) | Lofty (seller supplies the property; platform build and market-making) | **Rafflebox** (charity holds licence and money); **Propy-as-provider** (fees per closing); Raffall-type host platforms (not counted; review-site evidence only) |

**[H]** The asset-light options keep HEARTH out of property and ticket-money exposure. They also cap HEARTH at fee
revenue, and depend on someone else (charity, host or seller) being permitted to run the activity (R-025, R-031).

### 3.3 Revenue mechanisms (only where disclosed)
- **Transaction fees:** Lofty, 2.5%/3% [F].
- **Seller fee:** Lofty, 3% [F].
- **Entry and subscription revenue:** Omaze (amounts undisclosed) [F].
- **Management or service income:** Arrived (2022) [S].
- **Subscription + per-raffle fees:** Rafflebox (amounts undisclosed) [F].
- **Title/escrow fees:** Propy [I].
- **Advertising/sponsor value:** HGTV [I].
- **Charity proceeds:** St. Jude [F].

**No revenue amounts or margins were disclosed by any organization.**

### 3.4 Property sourcing strategies
1. Operator buys: Arrived [F/S] and RealT [S]. Omaze provides the house, but how it is acquired is unknown (Omaze G-10), so Omaze is not placed in any sourcing category.
2. Owner or seller lists equity and keeps a stake: Lofty.
3. Builder builds and sponsors furnish: HGTV, St. Jude.
4. Owner stakes their own property against entry fees: C-07, C-08, and Raffall per the review site.
5. Charity supplies prizes: Rafflebox.

**[H]** Options 2–5 lower HEARTH's pre-revenue capital. Each needs a different counterparty to agree (H-001, H-004,
H-006).

### 3.5 Demand and financial risks
- **Guarantees vs. realised losses.** Omaze's guarantees are documented, but no losses are shown [F].
- **Demand failure is documented** only in the skill contests (thresholds missed, refunds) [S] and, per a review
  site, one Raffall house competition (closed with refunds) [S].
- **RealT's distributions stopped** after property-condition, tax and enforcement problems [S]. That is an
  operating and financial failure; the evidence does **not** show a demand failure.
- **Regulator view of essay contests.** A regulator says most such contests fail for lack of entrants (WSGC) [F].
- **Financial risks seen [I]:**
  - pre-title fundraising (RealT);
  - inventory of unsold interests (Arrived, Lofty sellers);
  - prize committed before revenue (Omaze, HGTV);
  - winner tax burden driving cash choices (HGTV, St. Jude);
  - compliance filings and enforcement (Arrived WA order, Lofty DFPI order, RealT municipal suit).

### 3.6 Reusable product capabilities (model-agnostic) [I→H]
- Identity and eligibility (F-001–F-003).
- Property intake and title review (F-004).
- Disclosures and rules versioning (F-005/F-006).
- **Title and handoff through a licensed provider** (F-007; Propy-type).
- **Customer money in segregated or third-party accounts** (F-033; the Rafflebox pattern, and escrow at Propy).
- Admin console and audit log (F-008/F-009).
- Certified or independent draw (F-026).
- Reporting (F-012).

### 3.7 Model-dependent features
- **Prize paths:**
  - paid entry plus free route;
  - spend caps;
  - subscriptions;
  - early-entry tiers;
  - cash alternative or fallback;
  - charity allocation.
- **Charity raffle:** licence-driven ticketing and channel limits.
- **Skill contests:** judging workflow; thresholds and refunds.
- **Investment:**
  - Reg A or other offering flow;
  - series or LLC register;
  - distributions;
  - redemption and secondary market (deferred);
  - tokens (deferred).

### 3.8 Potential differentiation opportunities for HEARTH (hypotheses only — to test, not recommendations)
1. **Transparent title and funds sequencing.** No prize competitor discloses who holds the house before the award.
   A visible escrow/title process, with customer funds released only after title milestones, would address the
   biggest trust gap observed (RealT, Omaze G-01, HGTV G-02) [H].
2. **A service-platform role** for licensed charities or hosts, offering property sourcing, compliance workflow and
   title handoff, instead of a capital-intensive operator role. This depends on R-025 and R-031 [H].
3. **A conventional-records investment pilot**, which Arrived's evidence suggests can deliver the proposition without a token layer (*Inferred*, for technical verification; no source shows a token layer is required),
   with stronger property-operations oversight than RealT [H].
4. **Winner-economics design.** Cash options and cost packages disclosed up front [H].
5. **Published judging criteria with independent judges and escrowed fees**, if Model 13 is pursued. This addresses
   the weaknesses in C-07/C-08 [H].

### 3.9 Critical unresolved dependencies
- **Counsel questions:**
  - Pre-award title holder: R-022.
  - Funds before title: R-027.
  - Whether a commercial supplier can be paid, and supplier registration: R-025, R-031.
  - Skill status and thresholds: R-024, R-029.
  - Securities route and state notice filings: R-015, R-032.
  - Legal effect of on-chain records: R-030.
- **HEARTH inputs:** geography (Q-02), budget and funding limit (Q-04, Q-21).
- **Manual-reading gaps:**
  - Omaze accounts;
  - St. Jude terms;
  - HGTV official rules;
  - RealT documents;
  - Arrived offering circulars and fees;
  - Propy fees;
  - Rafflebox fee levels.

## Recommendation
Take sections 0–3 to the Day-10 review. Ask leadership to decide which roles to research in depth: **operator**
(capital-intensive) or **service platform** (asset-light), across the four paths. Flag Model 13 as resting on two
small case studies.

## Evidence
Evidence logs C-01 – C-11; regulator records (Lofty DFPI, Arrived WA DFI, WSGC guidance).

## Risks
- Evidence quality varies (tags per cell). Several companies' own documents could not be read automatically.
- Patterns come from four jurisdictions and may not transfer to HEARTH's geography (Q-02).

## Open questions
Q-02, Q-21, Q-24 (now moot for the minimum, still relevant for reporting); counsel R-022, R-024, R-025, R-027,
R-029 – R-032.
