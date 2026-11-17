# Lofty (C-01) — Executive Summary

*Competitor benchmark for HEARTH decision-makers · researched 2026-11-16 from public sources · tokenization/investment
comparison group (SRC-001 p.2). Not legal advice; no HEARTH operating model is implied or approved.*
Details: `evidence_log.md` (claim IDs `E-C01-###`), `company_profile.md`, `customer_journey.md`, `hearth_implications.md`.

**Evidence key:** **[IR]** independent record (regulator/ledger) · **[IC]** Lofty statement corroborated by an
independent record · **[L]** Lofty's own statement (website, terms, or property documents) — not independently verified.

## 1. Company overview
Lofty AI, Inc. operates lofty.ai and an iOS app [IC] (not the unrelated CRM lofty.com). Founder & CEO Jerry Chu [IC].
Terms governed by Delaware law, arbitration in Los Angeles [L]. Self-reported: "$100M+" invested, "40K+" investors,
"100+" properties in "about 40 U.S. markets" [L] — undefined metrics; the live marketplace also lists a
Dominican Republic property [L].

## 2. Target customers and value proposition
- **Retail investors** (US and international, 18+, not sanctioned): ~$50 shares, "daily" rent, "sell anytime, no
  lock-ups", voting rights, one 1099 [L].
- **Property owners:** sell up to 90% of equity (keep ≥10%) without new debt; 3% fee [L].

## 3. Operating model
A marketplace interface to smart contracts on the Algorand blockchain. Each property is moved into its own LLC
(seller page: Wyoming LLC) that is split into $50 shares, each represented by a property token [L; token existence IR].
Lofty states it does not control the protocol, broker orders, or settle trades [L]. In the one LLC document reviewed
(a Wyoming DAO LLC), members govern; a co-owner's company is the managing agent; Lofty AI has no standing authority [L].

## 4. Revenue sources and disclosed fees
| Fee | Amount | Paid by | Strength |
|---|---|---|---|
| Purchase fee | 2.5% | Investor | [L] help page only — no binding fee schedule found |
| Sale fee | 3% | Investor | [L] |
| Equity-sale fee | 3% of equity sold | Property owner | [L] |
| Market-order fee | "includes a 2.5% fee paid to market makers" | Investor | [L] — relation to purchase fee unclear |
| Offering costs (one property) | Closing $1,450; LLC formation $650; reserve $3,055; admin $62.50/month | Property LLC | [L] — **recipient not disclosed** |

Terms say trading fees accrue "to liquidity providers … and to Lofty" [L]. No revenue, volume or profit figures are
published; none are estimated here.

## 5. Customer ownership and economic rights
Four layers, which Lofty's marketing tends to merge:
1. **Legal title** — held by the property LLC [L; title records not checked].
2. **Entity interest** — LLC membership ("fractional member") [L].
3. **Economic right** — pro-rata rent/profit after property costs; secured lenders paid first [L, one property's OA].
4. **Digital token** — per-property Algorand token in a self-custodied wallet; in the reviewed OA, holding the token is
   the membership record and tokens are called "governance rights" [L; token IR]. How token units map to LLC shares is
   undocumented; one property's OA cites a different token ID than its live page [IR — conflict].

## 6. Financial and operational risks (as documented)
- Investors bear vacancy, payout pauses and value loss; Lofty guarantees no return of capital; liability capped at $100 [L].
- One sampled property: a co-owner who is also manager and managing agent paused a month's payout to settle fees owed to
  their own company, and members approved a refinance of up to $1.9M [L — co-owner statements].
- Money moves through Lofty's dollar token (USDL); conversion "cannot" be guaranteed 1:1 and may need compliance review;
  terms and marketing describe **different cash-out paths** and **custody** positions [L — unresolved].
- If Lofty fails, it says investors "would not lose" their investment, but who would run payouts, KYC, conversion and
  tax forms is undocumented [L].
- **Regulatory record:** a 2022 California DFPI consent order [IR] — the Commissioner's findings (neither admitted nor
  denied) concern interests in at least 75 Delaware LLCs offered and sold in California in 2021–22; respondents agreed to
  desist and refrain until qualification or an exemption, and were ordered to pay $37,500. Its relevance to today's
  structure is a question for counsel. A 2025 Form D filed by "Lofty Ventures Syndicate" has **no verified link** to Lofty AI.

## 7. Key product features
Marketplace filters; property pages with financials, operating statement, yield history, order book, documents and
manager ratings; per-property community; motion-and-vote governance with on-chain results; daily payouts; vendor KYC
(Footprint); card/bank/crypto funding (Stripe, Unifold); consolidated tax forms; seller buyback and owner-occupied
listings; referrals and rewards [L].

## 8. Five most important lessons for HEARTH (hypotheses)
1. **Name the ownership layers separately** (title, entity, economic right, any token) in every HEARTH model — Lofty's
   merged framing creates conflicts between marketing and binding terms.
2. **Property intake and verification** (inspection, appraisal, title, seller checks, document folder) transfers to
   every HEARTH path, prize or investment — a model-agnostic MVP candidate.
3. **Most customer-visible features do not need a blockchain** (Inferred, for technical verification); on-chain
   features add record-reconciliation risk (token-ID mismatch) and, per one co-owner, lender/insurer friction.
4. **Related-party and continuity controls are design requirements,** not afterthoughts: conflicts of interest, payout
   suspension rules, and a wind-down plan for any structure that holds customer value.
5. **Regulatory posture is the gating question for an investment path (OM-04),** and Lofty's history includes a state
   regulator order concerning LLC-interest offerings — route to counsel (R-003, R-015) before any OM-04 design work.

## 9. Critical unresolved questions
| # | Question | Owner |
|---|---|---|
| 1 | How would per-property LLC interests (and any token) be characterized for an OM-04-type HEARTH structure, by state? | Counsel (R-015) |
| 2 | Who holds customer money in transit, and what does a platform dollar token or in-app balance require? | Counsel / engineering (R-017) |
| 3 | What does Lofty's click-through investor contract contain, and what would HEARTH's equivalent be? | Counsel (G-04) |
| 4 | Who receives per-property formation/admin fees (affects fee benchmarks for WS-D)? | Research analyst (G-07) |
| 5 | Which HEARTH paths should competitor learnings be mapped to first; is a non-blockchain pilot acceptable? | HEARTH lead / founders (Q-01, Q-14) |

## 10. Evidence confidence and source references
- **Overall confidence: Medium for how Lofty *says* it works; Low for how it works in practice.** Of 80 claims, 6 are
  independent records, 3 independently corroborated, 68 Lofty/counterparty statements, 2 inferences, 1 unverified.
- 20 sources read in full (terms, privacy, help/product pages, 2 property pages, 1 operating agreement, 3 ledger records,
  DFPI page and order, SEC filing and searches); 3 secondary sources not relied on.
- 20 conflicts (2 Critical: custody; what investors hold) and 22 gaps (1 Critical: current regulatory basis — counsel).
- Key sources: SRC-002 Terms (updated 2026-05-01) · SRC-003 Privacy (2026-10-13) · SRC-004 How it works · SRC-006 Seller
  page · SRC-010/011 Property pages · SRC-015 Operating agreement · SRC-012–014 Ledger · SRC-016/017 DFPI · SRC-018/019 SEC.
  All accessed 2026-11-16; live data may have changed since.
