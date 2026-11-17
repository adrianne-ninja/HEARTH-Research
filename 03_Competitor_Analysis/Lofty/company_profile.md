# Competitor Profile — Lofty (C-01)

| Field | Value |
|---|---|
| Competitor ID | C-01 |
| Organization | Lofty AI, Inc. (lofty.ai) — *not* Lofty Inc. / lofty.com (real-estate CRM, unrelated) |
| Comparison group | Tokenization / investment |
| Group basis | Memo example (SRC-001 p.2) |
| Owner | Adrianne (Research analyst) |
| Date researched / last verified | 2026-11-16 / 2026-11-16 |
| Overall evidence status | **Verified from primary source (public pages)** — logged-in experience not observed; several items `Needs verification`. Audit 2026-11-16: 68 of 80 claims are Lofty's or a counterparty's own statements; only 9 are independent records or independently corroborated (evidence log §7.1) |
| Decision summary | `executive_summary.md` |
| Primary sources reviewed | Terms (SRC-002), Privacy (SRC-003), how-it-works (SRC-004), seller page (SRC-006), 2 property pages (SRC-010/011), 1 property operating agreement (SRC-015), Algorand ledger records (SRC-012–014), DFPI order (SRC-016/017), SEC EDGAR (SRC-018/019) |
| Evidence detail | `evidence_log.md` — claim IDs `E-C01-###`, conflicts `CF-##`, gaps `G-##` |

> Lofty's legal form is quoted in its own words. Nothing below states or implies that Lofty's structure, offerings or
> disclosures are, or are not, lawful. Self-reported metrics are company statements, not facts.

## In one paragraph

Lofty runs a website and iOS app where people buy and sell small "shares" of individual U.S. rental properties
(it states shares often cost about $50 or less). Each property sits in its own LLC; the shares are represented by a
property-specific token on the Algorand blockchain and trade against Lofty's own dollar token (USDL). Investors are
told they receive daily rent, can vote on property decisions and can sell anytime. Property owners list part of their
equity (keeping at least 10%) and pay a 3% fee on what they sell; investors pay stated fees of 2.5% to buy and 3% to
sell. (E-C01-013–016, 029, 031, 037, 042, 046)

## Profile — 20 dimensions

| # | Dimension | Finding | Label | Claim type | Claim IDs |
|---|---|---|---|---|---|
| 1 | Company & platform overview | Operator: Lofty AI, Inc. (terms, footer). Website + iOS app. Founder & CEO Jerry Chu; COO Max Ball. Stated backers include Y Combinator. In 2021–22 the company was a Delaware corporation headquartered in Los Angeles (per DFPI order). | Verified from primary source | Binding/disclosed; Self-reported (team/backers) | 001, 011, 012, 062 |
| 2 | Operating jurisdictions | **Investors:** US and international, except sanctioned persons/countries; 18+ (terms, FAQ). **Assets:** "about 40 U.S. markets" (self-reported), but the live marketplace also lists a Dominican Republic property and two "DAO" listings. **Entities:** terms governed by Delaware law (arbitration in Los Angeles); seller program moves deeds into **Wyoming** LLCs; sampled Rucker LLC is a **Wyoming DAO LLC** with a **Washington** managing agent; property located in Washington; Fallwood located in Missouri (its LLC state not verified). | Verified from primary source; CF-09 | Binding/disclosed; Self-reported | 004, 006, 007, 015, 017, 025, 071, 072 |
| 3 | Target customers | (a) Retail investors, US and international, seeking small-ticket rental exposure; (b) property owners seeking cash without new debt ("instead of refinancing or selling outright"); (c) property managers listed per property. | Verified from primary source | Operational description | 007, 046, 060 |
| 4 | Customer pain points (company framing) | High down payments and property prices "locking all but the wealthy out"; long, complex direct ownership (16-step list); illiquidity and lock-ups of other platforms; for sellers, need for cash without a HELOC/refinance. | Verified from primary source | Self-reported (framing) | SRC-004, SRC-005, SRC-006 |
| 5 | Value proposition | Investors: "Daily rental income", "Sell anytime. No lockups", ~$50 entry, voting rights, consolidated 1099. Sellers: sell up to 90% of equity, keep existing mortgage, no new debt, 3% fee only. Company assurance that investors "would not lose" their investment if Lofty fails — alongside disclaimers of partial or total loss. | Verified from primary source | Self-reported | 042, 044, 049, 061, 073, 074 |
| 6 | Operating model | Marketplace operator of a website/wallet interface to smart contracts; Lofty states it does not control the "Protocol", does not broker orders, and does not facilitate execution or settlement. Per-property LLC (Wyoming; DAO LLC in sampled case), member-managed; an appointed managing agent (here a co-owner's company) handles financing/administration; Lofty AI acts for the LLC only when members authorize specific ministerial tasks (Rucker OA). For 2021–22, the DFPI order's findings (not admitted or denied) state that Lofty was manager of each Delaware "Lofty Holding LLC". | Verified from primary source | Binding/disclosed | 021, 025, 062, 076, 078 |
| 7 | Customer journey | See `customer_journey.md`. Public: browse → property page (financials, docs, order book) → sign up → KYC → deposit/card → buy (USDL conversion) → daily rent → vote/community → sell or withdraw. Logged-in steps **not observed**. | Mixed | — | 007, 008, 037–042 |
| 8 | **What customers actually receive** | Four layers, kept distinct: **(1) Legal property title** — held by the property LLC (company statement; deed moved into LLC; title records not checked). **(2) Entity ownership** — membership interest in that LLC ("fractional member"). **(3) Economic interest** — pro-rata share of rental income/profits and sale proceeds, after property-level expenses; subject to secured creditors first. **(4) Digital token** — a per-property Algorand Standard Asset held in a self-custodied wallet; in the sampled OA, holding the token is the LLC's record of membership, and the OA describes tokens as "governance rights". Mapping between token units and LLC shares is not publicly documented (on-chain supply 10⁹ units vs. ~9,303 shares for Fallwood). | Verified from primary source; Inferred (token mapping) | Binding/disclosed; Researcher analysis | 013–019, 023, 026–028; CF-20 |
| 9 | Property sourcing | Third-party owners list properties; must keep ≥10%; background check, inspection, appraisal stated. Property types: SFR, multifamily, STR, commercial, office, land, owner-occupied (owner pays investors a yield). Sampled: owner-occupied home with seller-paid yield schedule and buyback option; commercial building with NNN lease where the co-owner is also property manager and managing agent. | Verified from primary source | Operational description; Third-party | 046, 049, 050, 060; SRC-011 |
| 10 | Revenue model | **Disclosed:** investor trading fees (2.5% buy / 3% sell, platform orders only); seller fee 3% on equity sold; terms state trading fees accrue "to liquidity providers for the Protocol and to Lofty". **Not disclosed / inferred only:** whether Lofty receives the per-property LLC formation ($650 Fallwood) or monthly "LLC Admin & Filing" ($62.50 Fallwood) amounts; any USDL-related economics; market-making economics; lending product. No revenue, volume or margin figures used. | Verified (disclosed); Unknown (rest) | Operational description; Binding/disclosed | 029–035, 045; G-07, G-08 |
| 11 | Pricing & fees | Investor: 2.5% purchase, 3% sale; market orders "include a 2.5% fee paid to market makers" (relationship unclear, CF-16); blockchain gas fees borne by user; no AUM fees; property-management fees not billed directly but deducted at property level. Seller: 3% on equity sold; no upfront listing cost. Offering-level: closing costs, LLC formation, operating reserve shown per property. **No binding fee schedule found** — fees appear on marketing/help pages only. | Verified from primary source | Operational description | 029–036; CF-08, CF-12, CF-16 |
| 12 | Payment & money flows | Card/Apple Pay/bank via **Stripe**; crypto deposits; **Unifold** for wallet deposits. Purchases converted to **USDL** and executed by smart contract; sale proceeds in USDL; USDL→USDC 1:1 via Lofty (may need compliance review; 1:1 not guaranteed); USDC→USD via third-party exchanges (terms) **or** bank withdrawal within 4 business days (marketing) — CF-02. Rent paid daily (currency not stated). Seller receives funds "as investors buy". See money-flow diagram in `customer_journey.md`. | Verified from primary source; Needs verification (CF-02, CF-03) | Binding/disclosed; Operational description | 037–043 |
| 13 | Identity & eligibility verification | 18+/age of majority; sanctions screening; KYC via **Footprint** (name, DOB, SSN/TIN, address, phone, ID images, selfie match). Trigger conflict: FAQ says verification before investing; home FAQ says KYC/KYB only for >$200, other deposit methods and withdrawals (CF-10). ID verification required to vote. No accreditation requirement found on the retail marketplace. | Verified from primary source | Binding/disclosed; Operational description | 006–010, 052 |
| 14 | Ownership & transfer mechanisms | Transfers on Algorand via smart contracts; market or limit orders; no lock-up, no holding period stated. Exit also via member vote to sell the property or a seller buyback (Fallwood: option to 2035 at 2%/yr appreciation or $60/share earlier). Sampled OA: transfers restricted to smart-contract rules; members' sole remedy limited to token return or refund; secured creditors paid first on dissolution; dissolution requires unanimity. Two different ledger assets carry the Rucker ticker (CF-11). | Verified from primary source | Binding/disclosed | 018, 022–024, 050, 077; CF-11 |
| 15 | Communications | Per-property Community channel; manager posts updates there, by email and in a "Property Updates" section; governance by motion/second/discussion/vote (Robert's Rules), with on-chain recording of results; push notifications (rent received, orders); support@lofty.ai. Owner-proposed vote texts are posted unedited with a Lofty accuracy disclaimer. | Verified from primary source | Operational description | 052–058 |
| 16 | Visible product features | Marketplace filters (market, manager, cash flowing, single/multi-family, vacation, commercial, owner-occupied, seller buyback, no mortgage); property pages with photos, financials, operating statement, yield history, order book, projected-returns calculator, due-diligence document folder, manager profile and ratings, investor reviews, community; seller intake form; calculators, glossary, market data, comparison pages; referral and rewards. | Verified from primary source | Operational description | 008, 010, 059 |
| 17 | Technology & integrations | Algorand blockchain; per-property ASA tokens (created by an address beginning "LOFTY…"); USDL dollar token; smart-contract governance apps; non-custodial "Lofty Wallet" (recoverable in other Algorand wallets); vendors: Footprint, Stripe, Unifold, AWS, Apple, PostHog, Bugsnag; Dropbox for documents. Blockchain-dependence analysis in `hearth_implications.md` §3 (Inferred, for technical verification). | Verified from primary source; Inferred | Binding/disclosed; Researcher analysis | 010, 016, 026, 027, 037, 076 |
| 18 | Regulatory & operational dependencies | **Public records (described only):** California DFPI Consent Order, Nov 2022 — respondents Lofty AI, Inc., Jerry Chu, Max James Ball; the Commissioner's findings concern interests in ≥75 Delaware "Lofty Holding LLC"s offered and sold in California from about Apr 2021 to Mar 2022; respondents neither admitted nor denied findings; desist-and-refrain until qualification or exemption; $37,500 penalty. **Form D** by "BR-0429 Fund I, a series of Lofty Ventures Syndicate, LP" — relationship to Lofty AI **not established**. No EDGAR filer named "Lofty AI" found. Lofty states it is not a registered broker-dealer, investment adviser, or SEC-registered in any capacity. **Operational dependencies:** Algorand; USDL convertibility; Stripe/Footprint/Unifold; property managers and co-owners; lenders/insurers (Rucker co-owner reports lender and insurer friction with the DAO LLC form). Treatment of current offerings → questions for counsel (R-015–R-019). | Verified from primary source; Needs verification (Form D link) | Binding/disclosed (regulator) | 002, 003, 062–067; SRC-011 |
| 19 | Potential lessons for HEARTH | See `hearth_implications.md` — hypotheses only, each conditional on operating model. | Hypothesis | — | — |
| 20 | Evidence gaps & unresolved questions | 22 gaps (evidence log §4); 20 conflicts (§3). Highest priority: USDL mechanics and custody (G-05, CF-02/03), token-to-share mapping and token ID mismatch (E-C01-028, CF-11), fee recipients (G-07), current regulatory basis (G-13 → counsel), operational continuity if Lofty fails (G-15). | Open question | — | — |

## Who bears the risk — failure scenarios (from documents; no legal conclusions)

| Scenario | What the cited documents say | Who appears to bear it | Label | Claim IDs |
|---|---|---|---|---|
| Rent stops (vacancy, tenant default, fee dispute) | Rent is paid "whenever the property is earning rent"; Rucker co-owner suspended one month's yield to settle deferred management fees owed to the co-owner's own company | Investors (reduced/no distributions) | Verified from primary source (co-owner statement unverified) | 042, 047 |
| Property value falls / total loss | "may result in partial or total loss"; Lofty "does not guarantee … return of capital" | Investors | Verified from primary source | 074 |
| Mortgage or secured-loan default | Fallwood: co-owner pays the mortgage; Rucker OA: secured creditors paid before members; members voted a cash-out refinance up to $1.9M | Investors behind secured lenders; consequence of a co-owner payment default **not disclosed** | Verified / Unknown | 023, 051, 054; G-15 |
| Lofty ceases operations | Company says LLCs stay intact and investors "would not lose" investment; OA gives Lofty no standing management authority; terms let Lofty modify or eliminate products | Unclear — who would run rent distribution, KYC, USDL conversion, tax forms is not documented | Self-reported; Unknown | 021, 073; G-15 |
| USDL/USDC de-peg or conversion delay | "Lofty cannot guarantee a 1:1 conversion"; compliance review may take days | User | Verified from primary source | 038; CF-01 |
| Smart-contract / blockchain failure, irreversible transactions | Users assume these risks; Lofty liability capped at $100 | User | Verified from primary source | 005, 076 |
| Manager or co-owner conflict of interest | OA permits self-dealing absent defined "bad faith"; fiduciary duties may be reduced; managing agent can bind the LLC toward third parties | Investors (governance remedy: vote to replace) | Verified from primary source | 024, 025, 048 |
| Governance capture by a large co-owner | Co-ownership properties use algorithmic vote scaling | Mitigation exists; method not reviewed | Verified / Open question | 054, 055; G-11 |
| Regulatory action | 2022 DFPI order (desist and refrain, penalty) concerned earlier offerings | Platform and investors (impact unknown) | Verified from primary source (facts only) | 062–064; R-015 |

---

## Recommendation
Use Lofty as the primary reference case for a *tokenized fractional-investment* path (OM-04) — especially for its
property-intake, disclosure and per-property governance patterns — while treating its regulatory history, custody
model and token/LLC mapping as open questions for counsel and engineering rather than templates.

## Evidence
80 claims from 20 sources read in full (evidence log §1–2), including binding terms, a property operating agreement,
public ledger records and a regulator order.

## Risks
- Most commercial detail (fees, yields, metrics) comes from marketing/help pages, not a binding fee schedule.
- Two sampled properties differ materially; generalizing either would mislead.
- Regulatory items are historic or of uncertain relevance; none should be read as approval or as a compliance finding.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Which legal characterization applies to what Lofty investors hold (LLC interest vs. token vs. governance right), and what would apply to a comparable HEARTH structure? | Counsel | R-015 / R-016 | Week 2 (first-pass legal questions) |
| How do USDL, the wallet and the "cash balance" interact, and who holds funds in transit? | Counsel / engineering | R-017 | Week 2 |
| Is the Form D issuer affiliated with Lofty AI? | Research analyst | G-12 | Before C-01 is cited externally |
| Is the token-ID change for LFTY0477 a migration, and how are holders mapped? | Research analyst | CF-11 | Optional |
