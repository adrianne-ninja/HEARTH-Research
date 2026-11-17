# Lofty (C-01) — Implications for HEARTH

| Field | Value |
|---|---|
| Competitor | C-01 Lofty AI, Inc. |
| Date | 2026-11-16 |
| Status | **Hypotheses and questions only.** No operating model is approved (tracker A-001). Nothing here recommends a model or states that any structure is lawful. |
| Evidence | Claim IDs → `evidence_log.md` |

Candidate HEARTH paths referenced below: **OM-01** Model 12 commercial free-entry sweepstakes · **OM-02** Model 04
charity-led raffle · **OM-03** Model 13 skill competition · **OM-04** fractional/tokenized investment (tracker
`Operating Models`). Lofty is directly comparable only to **OM-04**; anything it does with *investment* mechanics
does not transfer to OM-01–03 (SRC-001 p.2: distinguish what a competitor offers from what HEARTH may offer).

---

## 1. Competitor capability vs. what HEARTH may be able to offer

| # | Lofty capability (observed) | Relevant HEARTH path(s) | Legal / technical dependency before HEARTH could consider it | Label |
|---|---|---|---|---|
| 1 | Per-property LLC holding title; buyers become members (E-C01-013–015) | OM-04 only | Securities characterization and any exemption/registration, state by state (R-015); title and lender acceptance (R-016) | Hypothesis |
| 2 | Per-property token as membership record; self-custodied wallet (E-C01-016–018, 041) | OM-04 only (conditionally) | Custody/money-transmission questions; whether a token is needed at all (§3) | Hypothesis |
| 3 | Platform dollar token (USDL) for settlement; fiat on/off-ramps (E-C01-037–040) | OM-04 only | Stable-value token issuance, redemption and custody questions (R-017); payment-processor acceptance | Open question |
| 4 | Secondary trading 24/7 with market/limit orders (E-C01-029–030, 079) | OM-04 only | Trading-venue / broker questions (R-015); liquidity cannot be assumed | Open question |
| 5 | Daily rent distribution (E-C01-042) | OM-04 only | Distribution mechanics, tax reporting, payment costs | Hypothesis |
| 6 | Seller lists part of equity, keeps ≥10%, sets price, pays 3% fee (E-C01-031, 046) | OM-04; partially relevant to OM-01/02 *property sourcing* | For prize models, property is a prize, not equity — sourcing terms differ entirely | Hypothesis |
| 7 | Property intake: background check, inspection, appraisal, due-diligence folder (E-C01-046, 059) | **All paths** | Vendor selection; what HEARTH must verify before any public launch ("secured property/prize", R-004) | Hypothesis |
| 8 | Transparent per-property financials and operating statement (E-C01-035) | OM-04; OM-02 (charity reporting) | Accuracy controls; who prepares statements | Hypothesis |
| 9 | Per-property Community channel, updates, emails, push notifications (E-C01-057) | **All paths** (winner/entrant comms for prize models) | Moderation; disclosure rules for prize promotions | Hypothesis |
| 10 | Member governance votes (motion/second/vote; on-chain record) (E-C01-052–055) | OM-04 only | Governance design; LLC law; voting-weight fairness with large co-owners | Hypothesis |
| 11 | KYC via vendor; SSN/ID collection; sanctions screening (E-C01-006–010) | **All paths** (eligibility/age/residency checks for prize models; KYC/AML for investment) | Which checks each model requires (R-013); privacy obligations (R-014) | Hypothesis |
| 12 | Consolidated tax forms (1099-DIV/1099-B) (E-C01-061) | OM-04; prize models need winner tax reporting instead | Tax advice (R-008) | Open question |
| 13 | Seller buyback / seller-paid yield on owner-occupied homes (E-C01-049–050) | OM-04 only | Consumer-protection and disclosure questions | Open question |

## 2. Ownership layers — lesson for HEARTH's own design

Lofty shows how easily four different things get merged in marketing ("your shares are direct ownership"):

| Layer | Lofty (sampled) | Question HEARTH must answer for *each* path |
|---|---|---|
| Legal property title | Property LLC (stated; not checked in title records) | Who holds title before, during and after the campaign/offering? (SRC-001 p.7 prompt) |
| Entity ownership | LLC membership | Does the customer hold any interest in an entity at all? (Not in prize models.) |
| Economic interest | Pro-rata rent/profits after expenses; secured lenders first | What, exactly, is the customer's economic right — a prize chance, a refund right, a profit share? |
| Digital token | ASA per property; OA treats holding as membership record and calls tokens "governance rights" | If a token exists, what does it legally represent, and what happens if token records and legal records diverge (cf. Lofty's two token IDs for one property, CF-11)? |

**Hypothesis H-L1:** HEARTH's customer-facing materials should name each layer separately for whichever model is
chosen, to avoid the framing conflicts recorded for Lofty (CF-04, CF-07, CF-08, CF-20). — *Hypothesis; validate with counsel.*

## 3. Which capabilities need a blockchain? (Inferred — for technical verification)

| Capability | Lofty's implementation (source) | Could a conventional design deliver the same customer outcome? | Label |
|---|---|---|---|
| Ownership register | Per-property ASA; on-chain holding = membership record (E-C01-016, 018) | Plausibly yes — cap-table database or transfer-agent register. The token adds public verifiability and portability, but also creates the token↔legal-record reconciliation problem seen in CF-11 / E-C01-028. | Inferred |
| Trade execution & settlement | Algorand smart contracts; USDL (E-C01-037, 078) | Plausibly yes technically (central order book + payment processor); the regulatory consequences of either design are a counsel question, not a technical one. | Inferred |
| 24/7 peer-to-peer transfer outside the platform | Possible directly via smart contracts without Lofty fees (E-C01-033) | **No** — off-platform self-custodied transfer is the one capability that inherently depends on a public blockchain. Whether HEARTH would *want* it is a separate question. | Inferred |
| Daily distributions | Daily "rent run" (E-C01-042) | Yes — batch payouts via ledger + processor; per-payout cost and frequency trade-offs need engineering input. | Inferred |
| Governance voting & audit trail | On-chain voting applications; results linked publicly (E-C01-054) | Yes — e-voting tool with signed audit log; on-chain adds tamper-evidence. | Inferred |
| Legal entity form | Wyoming **DAO** LLC, where the OA says the smart contract prevails over the agreement (E-C01-017, 020) | This entity form is tied to a smart contract by design. A conventional LLC would not need one — and the Rucker co-owner reports lender/insurer friction with the DAO LLC form (SRC-011). | Inferred |
| Wallet / custody | Non-custodial "Lofty Wallet" (E-C01-041) | Not needed in a conventional design; custody would then sit with a regulated provider — a counsel/engineering question (R-017). | Inferred |
| Public transparency of supply/holders | Ledger asset records (SRC-012–014) | Partly — published reports could disclose the same; independent verifiability is weaker. | Inferred |

**Hypothesis H-L2:** For a first HEARTH pilot under any path, most customer-visible capabilities Lofty offers could be
prototyped without a blockchain; on-chain features would be a conditional later phase (consistent with SRC-001 p.3 F
"flag any blockchain … requirements as conditional" and kickoff question Q-14). — *Hypothesis; for technical verification.*

## 4. Risk-allocation lessons

| Observation (Lofty) | Implication to test for HEARTH | Label |
|---|---|---|
| Rent paused for a month to settle a related-party manager's deferred fees (E-C01-047) | Any HEARTH path that pays recurring income needs disclosed rules for fee deferrals, related-party contracts and payout suspensions | Hypothesis |
| Co-owner/manager/managing agent can be the same party; self-dealing permitted absent "bad faith" (E-C01-024–025) | Conflict-of-interest controls and disclosure would be a design requirement, not an add-on | Hypothesis |
| Secured lenders rank first; members voted a refinance of up to $1.9M (E-C01-023, 054) | If HEARTH properties carry debt, customers' position relative to lenders must be explicit (relevant to "who bears the loss", SRC-001 p.7) | Hypothesis |
| Platform-failure assurance rests on LLC separateness; operational continuity is undocumented (E-C01-073; G-15) | HEARTH should document a wind-down / successor-servicer plan for any structure holding customer value | Hypothesis |
| Regulatory history: 2022 California consent order concerning earlier LLC-interest offerings (E-C01-062–063) | Treat state-level securities questions as a launch gate for OM-04 (already R-003) | Open question |
| Lender and insurer friction with novel entity form (SRC-011, co-owner statement) | Title, lender and insurer acceptance are operational dependencies for any property-holding structure (R-009, R-016) | Hypothesis |

## 5. Candidate MVP features (conditional — not recommendations)

Labels follow SRC-001 p.3 E (MVP / Phase 2 / Future / Excluded) **as hypotheses**; final prioritization belongs to
HEARTH (SRC-001 p.6).

| Feature (inspired by Lofty) | Model-agnostic? | OM-01 / 02 / 03 (prize / charity / skill) | OM-04 (investment) | Must not be built before legal approval? | Label |
|---|---|---|---|---|---|
| Property intake & verification checklist (inspection, appraisal, title, seller background) | **Yes** | MVP candidate | MVP candidate | No (internal ops) | Hypothesis |
| Public property page with documents folder and plain-language disclosures | **Yes** | MVP candidate (prize property page + official rules link) | MVP candidate | Content needs counsel review | Hypothesis |
| Identity/eligibility check via vendor | **Yes** (scope differs) | MVP candidate (age/residency/eligibility) | MVP candidate (KYC/AML) | Scope set by counsel (R-013) | Hypothesis |
| Updates feed + email/push notifications per property/campaign | **Yes** | MVP candidate | MVP candidate | No | Hypothesis |
| Payments via processor | **Yes** (if any payment is permitted) | Depends on whether paid entry is permitted at all (SRC-001 p.3; A-008) | Depends on offering structure | **Yes** | Open question |
| Per-property financial / operating statement | No | Phase 2 (charity reporting, OM-02) | MVP candidate | No | Hypothesis |
| Member governance voting | No | Excluded | Phase 2 | Yes | Hypothesis |
| Recurring income distributions | No | Excluded | Phase 2 | **Yes** | Hypothesis |
| Secondary trading / order book | No | Excluded | Future | **Yes** | Hypothesis |
| Tokenized ownership register / wallet | No | Excluded | Future (conditional, §3) | **Yes** | Hypothesis |
| Platform stable-value token | No | Excluded | Excluded unless counsel and engineering advise otherwise | **Yes** | Hypothesis |
| Consolidated tax reporting | Partly | Winner tax forms (OM-01–03) | Investor tax forms | Tax advice first (R-008) | Hypothesis |

## 6. Differentiation opportunities (hypotheses)

- **Disclosure clarity:** Lofty's binding terms and marketing diverge on several points (CF-01–CF-04, CF-08). A HEARTH
  differentiator could be one consistent, layered disclosure set. — *Hypothesis H-L3; test in customer interviews (WS-A).*
- **Verified-before-launch property:** Lofty publishes inspection/appraisal materials per property. Any HEARTH path
  could make "property secured and verified" visible before launch (memo gating issue). — *Hypothesis H-L4.*
- **Simpler first product:** Lofty's stack (tokens, stable-value token, wallet, DEX protocol, DAO LLCs) is complex.
  A manual or limited pilot (Q-14) could test demand without that stack. — *Hypothesis H-L5.*

## 7. Questions for counsel generated by this pilot (added to tracker `Legal Risk Questions`)

| ID | Question |
|---|---|
| R-015 | For an OM-04-type structure, how would interests in a per-property LLC (and any token representing them) be characterized under federal and relevant state securities laws, and what registration, qualification or exemption analysis would be needed in each target state? (Context: 2022 California DFPI consent order concerning Lofty Holding LLC interests, SRC-017.) |
| R-016 | What title, lender, insurer and recording issues arise if property is held in a DAO-type LLC or any novel entity form, and in which states? (Context: co-owner statements on SRC-011.) |
| R-017 | If customers' funds are converted into a platform-issued dollar token or held as an in-app balance, what custody, money-transmission and consumer-protection questions arise, and who must hold the funds? (Context: CF-02, CF-03.) |
| R-018 | What disclosure obligations would apply to marketing claims such as "daily rent", "sell anytime" or "you would not lose your investment", and how must they be reconciled with risk disclosures? (Context: CF-04, CF-17.) |
| R-019 | How should related-party roles (seller as co-owner, property manager and managing agent) be disclosed and controlled, and what duties would HEARTH owe customers in such arrangements? (Context: E-C01-024–025, 047.) |

---

## Recommendation
Carry forward the model-agnostic capabilities (property intake/verification, document transparency, eligibility
checks, communications) as MVP *candidates* for every path; treat all investment mechanics (tokens, trading,
distributions, stable-value token, governance) as OM-04-only and conditional on counsel's answers to R-015–R-019.

## Evidence
`company_profile.md` dimensions 8–18; `evidence_log.md` §2–3; customer journey and money-flow diagram.

## Risks
- Over-learning from a single investment competitor could bias HEARTH toward OM-04; prize comparables (C-04–C-06)
  must be profiled before any cross-model comparison.
- Technical "could be conventional" judgements are inferences, not engineering estimates.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Which HEARTH paths should competitor learnings be mapped to first? | HEARTH lead | Q-01 at kickoff | Kickoff |
| Is a manual/limited pilot without on-chain features acceptable? | HEARTH founders | Q-14 | Kickoff |
| R-015 – R-019 | Counsel | Include in Week 2 first-pass legal questions | Week 2 |
