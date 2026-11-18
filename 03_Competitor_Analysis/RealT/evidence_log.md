# RealT (C-02) — Evidence Log

| Field | Value |
|---|---|
| Competitor ID | C-02 |
| Pathway | A — Fractional real-estate investment (methodology v1.2 §10.2) |
| Access date | **2026-11-17** (all sources) |
| Retrieval method | Web search + public page-reading agents with explicit URL allow-lists (Q-19 confirmed by HEARTH lead, reported by the researcher 2026-11-17). No scripted retrieval, public APIs, automated SEC requests or raw captures. Material quotes re-checked by a second independent read ("Passes") |
| Access restrictions met | **realt.co refused automated requests (HTTP 403)** for robots.txt and terms → no RealT-authored document read; recorded as gap G-01, not bypassed (no archives, mirrors or alternative fetchers). outliermedia.org, medium.com and clickondetroit.com robots.txt disallow Claude/anthropic agents → not read. Outlier Media stories were read only where **republished** by michiganpublic.org / bridgedetroit.com, whose robots.txt permit access |
| Evidence character | **All substantive evidence is press reporting (T5)** of company statements, a municipal lawsuit and court orders. Labels are therefore `Secondary source`; allegations are recorded as allegations, not findings (§7.2) |
| Plan | `research_plan.md` |

### Scope

| Scope code | Unit | Evidence status |
|---|---|---|
| **RLT-DET** | RealT's Detroit portfolio and related entities, 2023 – Mar 2026 (as reported) | Press (Secondary) |
| RLT-OTH | Other U.S. cities mentioned (Cleveland, Chicago) | Mentioned only; not researched |
| RLT-2026H2 | Developments after March 2026 (fiduciary, liquidation) | Search summaries only (UV) — gap G-07 |

Levels: **IR** independent record · **IC** corroborated by an independent outlet · **SS** single source statement · **AN** analysis · **UV** unverified.
Passes: **×2** confirmed on a second independent read · **×1** single read.

---

## 1. Source register

| Source ID | Tier | Publisher | Title | Exact URL | Date shown | Passes |
|---|---|---|---|---|---|---|
| SRC-049 | T5 | Michigan Public (Outlier Media reporting, republished) | "'The model no longer works:' Crypto landlord's Detroit enterprise is crumbling" | https://www.michiganpublic.org/social-justice/2026-03-20/the-model-no-longer-works-crypto-landlords-detroit-enterprise-is-crumbling | Published 2026-03-20 | ×2 |
| SRC-050 | T5 | Michigan Public (Outlier Media investigation, republished; originally 2025-07-09) | "Crypto real estate company RealT collected millions from investors for Detroit properties it doesn't own" | https://www.michiganpublic.org/economy/2025-07-25/crypto-real-estate-company-realt-collected-millions-from-investors-for-detroit-properties-it-doesnt-own | Published 2025-07-25 | ×2 |
| SRC-051 | T5 | BridgeDetroit (republication of SRC-049 — **not independent**) | "Crypto landlord RealT's Detroit enterprise owes city millions" | https://www.bridgedetroit.com/realt-detroit-crypto-landlord-owes-city-millions/ | 2026-03-21 | ×2 |
| SRC-052 | T5 | BridgeDetroit | "Detroit sues blockchain real estate firm that owns rentals with hundreds of violations" | https://www.bridgedetroit.com/detroit-sues-blockchain-real-estate-firm/ | 2025-07-03 | ×2 |
| SRC-053 | T5 | BridgeDetroit | Court order on rent and repairs (TRO) | https://www.bridgedetroit.com/real-token-detroit-rent-repairs/ | 2025-07-24 | ×2 |
| SRC-054 | T5 | WDET 101.9 FM | "Detroit suing blockchain-based real estate firm for neglecting hundreds of properties" | https://www.wdet.org/2025/07/03/detroit-suing-blockchain-based-real-estate-firm-for-neglecting-hundreds-of-properties/ | 2025-07-03 | ×2 |
| SRC-055 | — (method) | RealT / realt.co | robots.txt and Terms & Conditions — **HTTP 403 to automated requests** | https://realt.co/robots.txt ; https://realt.co/terms-and-conditions/ | — | n/a |

## 2. Claims

| Claim ID | Dim. | Claim | Source · location | Excerpt (verbatim) | Label | Claim type | Scope | Limitations | Level | Passes |
|---|---|---|---|---|---|---|---|---|---|---|
| E-C02-001 | 3, 8 | RealT buys properties and divides them into digital tokens | SRC-050 | "The company buys properties, subdivides them into thousands of digital tokens" | Secondary source | Third-party | RLT-DET | Reporter's description; RealT documents unread (G-01) | SS | ×2 |
| E-C02-002 | 1, 17 | Marketed as a decentralized real-estate security-token platform; Florida-based | SRC-054 | "is a Florida-based company that markets itself as a decentralized real estate security token platform." | Secondary source | Third-party | RLT-DET | Chain(s) not named in sources read (G-06) | IC (SRC-052 "Florida-based") | ×2 |
| E-C02-003 | 2, 13 | U.S. residents may not invest | SRC-050 | "U.S. residents are barred from investing." | Secondary source | Third-party | RLT-DET | Offering basis unverified (G-04) | SS | ×2 |
| E-C02-004 | 3, 10 | Entry ticket from $50 via a crypto wallet; pitched to foreign investors | SRC-050 | "For as little as $50, anyone with a crypto wallet could buy into a portfolio of 39 homes on Detroit's eastside." | Secondary source | Third-party | RLT-DET (39-home bundle, 2023) | One offering | SS | ×2 |
| E-C02-005 | 8 | Company website: token owners collect rent and vote | SRC-052 | owners "can collect revenue from rent, and vote on property decisions," | Secondary source | Self-reported (quoted by press) | RLT-DET | Company website quoted by reporter, not read directly | SS | ×1 |
| E-C02-006 | 5 | Self-reported scale: 65,000+ registered investors since 2019 | SRC-052 | "Since 2019, the company says it has garnered more than 65,000 registered investors." | Secondary source | Self-reported performance | Platform-wide | "Registered", not active/invested | SS | ×1 |
| E-C02-007 | 5 | Reported Detroit scale: 650+ tokenized properties (2025); about 700 homes and apartment buildings (2026) | SRC-050; SRC-049 | "the more than 650 tokenized properties scattered throughout Detroit's neighborhoods" | Secondary source | Third-party | RLT-DET | Counts vary by definition (CF-03) | SS | ×2 |
| E-C02-008 | 1, 9 | Lawsuit names RealT and 165 related corporate entities | SRC-052 | "a lawsuit against Real Token and 165 related corporate entities" | Secondary source | Third-party (lawsuit as reported) | RLT-DET | Entity types/roles not documented | IC (SRC-054 "165 affiliated companies") | ×2 |
| E-C02-009 | 9, 12 | **Sequence:** RealT signs a purchase agreement, then lists the property to raise funds | SRC-050 | "RealT signs a purchase agreement with the seller before putting the property on its marketplace to raise funds." | Secondary source | Third-party (citing company offering memo) | RLT-DET | Offering memo itself not read (G-01) | SS | ×2 |
| E-C02-010 | 8 | RealT claims token holders are legal owners | SRC-050 | "The company claims its tokenholders are legal owners of properties." | Secondary source | Self-reported (as reported) | RLT-DET | — | SS | ×2 |
| E-C02-011 | 9 | Deeds for a 39-home bundle still list a third-party seller entity as owner | SRC-050 | "The deeds for all the homes still list the owner as Brewer Park Homes LDHA LP — not RealT" | Secondary source | Third-party (reporter citing deed records) | RLT-DET (39-home bundle) | Deed records not read directly (G-05) | SS | ×2 |
| E-C02-012 | 10 | Investors paid more than $2.72m for that bundle; all tokens sold Jul 2023 – Mar 2024 | SRC-050 | "Collectively, investors shelled out more than $2.72 million for the bundle" | Secondary source | Third-party | RLT-DET (39-home bundle) | Sales data per a third-party platform | SS | ×2 |
| E-C02-013 | 9, 14 | Company response: final payment due by May 2026; 80% paid; seller documentation and "title issues" blamed | SRC-050 | "RealT has until May 2026 to make a final payment on the acquisition and has already paid 80% of the purchase price" | Secondary source | Self-reported (spokesperson, as reported) | RLT-DET | Disputed by the seller side in the same article; outcome after May 2026 unknown (G-07) | SS | ×2 |
| E-C02-014 | 9 | County deed records show RealT as owner in only three cases (of the set examined by the reporter) | SRC-050 | "In only three cases do records at the Wayne County Register of Deeds indicate that RealT is the owner." | Secondary source | Third-party | RLT-DET | Which property set is meant is not restated in the excerpt | SS | ×2 |
| E-C02-015 | 12 | Distributions continued weekly in 2025, reportedly including for properties not collecting rent | SRC-050 | "Yet, RealT continues to pay out dividends nearly every week, for nearly every property." | Secondary source | Third-party | RLT-DET | Funding source of those payouts not documented | SS | ×2 |
| E-C02-016 | 4, 18 | Marketing claims reported: 2% vacancy and a 10% return | SRC-050 | "The company has claimed a 2% vacancy rate when marketing properties to investors." / "Yet RealT promised investors a 10% return." | Secondary source | Self-reported (as reported) | RLT-DET | Reporter contrasts with postal-data vacancy (CF-02) | SS | ×2 |
| E-C02-017 | 12 | Each property has a management company that sources tenants, collects rent and manages repairs (company website) | SRC-052 | Each property has a management company that "sources tenants, collects rent, and manages repairs" | Secondary source | Self-reported (quoted by press) | RLT-DET | — | SS | ×1 |
| E-C02-018 | 14 | Company blamed former property managers for misusing funds | SRC-052 | "each management company, in its own way, stole these funds to the detriment of RealToken" | Secondary source | Self-reported (company statement) | RLT-DET | Allegation by the company; not adjudicated in sources read | SS | ×2 |
| E-C02-019 | 18 | City of Detroit filed a nuisance lawsuit on 2 July 2025 covering more than 400 residential properties | SRC-052 | "filed by the city of Detroit on July 2 against Real Token, a Florida-based blockchain real estate company" | Secondary source | Third-party (lawsuit as reported) | RLT-DET | Complaint not read directly (G-05) | IC (SRC-054, SRC-050) | ×2 |
| E-C02-020 | 18 | Complaint alleges none of the 408 properties had a certificate of compliance | SRC-052 | "None of the 408 properties — occupied or vacant — at the center of the litigation have a certificate of compliance" | Secondary source | Third-party — **allegation** | RLT-DET | Allegation, not a finding | SS | ×2 |
| E-C02-021 | 18 | City sought $500,000 in blight tickets; suit alleges hundreds of thousands in unpaid property taxes | SRC-052; SRC-054 | "We want our $500,000 in tickets. We want to be paid that which they owe," | Secondary source | Third-party (city statement) | RLT-DET | Claimed amounts; company disputes some (E-C02-023) | IC | ×2 |
| E-C02-022 | 14, 18 | Temporary restraining order (22 Jul 2025): no rent collection or evictions without a certificate of compliance; tenants notified of an escrow account | SRC-053 | "cannot collect rent from any tenant living in the properties they own until those rentals have a certificate of compliance" | Secondary source | Third-party (court order as reported) | RLT-DET | Order text not read (G-05) | IC (SRC-049 describes escrow order) | ×2 |
| E-C02-023 | 14 | Company said the order was premature and that over $220,000 of infractions were unrelated to safety | SRC-053 | "Real Token said it can show that more than $220,000 in infractions are unrelated to safety" | Secondary source | Self-reported (company statement) | RLT-DET | — | SS | ×2 |
| E-C02-024 | 12, 14 | Rent paid into an escrow account usable only for repairs (2026 description of the order) | SRC-049 | "all rent from RealT's tenants had to go into an escrow account that can only be used for repairs" | Secondary source | Third-party | RLT-DET | — | IC (SRC-053) | ×2 |
| E-C02-025 | 12, 14 | Feb 2026: RealT told investors it would suspend weekly distributions; "The model no longer works" | SRC-049 | "The model no longer works," the email said. | Secondary source | Self-reported (investor email, quoted by press) | RLT-DET | Email not read directly | SS | ×2 |
| E-C02-026 | 14 | Almost all weekly payouts stopped by March 2026 | SRC-049 | "The company has stopped almost all weekly payouts to investors." | Secondary source | Third-party | RLT-DET | — | SS | ×2 |
| E-C02-027 | 14 | Company plans partial portfolio sales; 28 homes proposed for sale | SRC-049 | "So far, it's proposed selling 28 homes." | Secondary source | Third-party | RLT-DET | Status after March 2026 unknown (G-07) | SS | ×2 |
| E-C02-028 | 12 | In-house manager has essentially stopped day-to-day maintenance | SRC-049 | "The company's in-house property management company, New Detroit PM, has essentially stopped day-to-day maintenance." | Secondary source | Third-party | RLT-DET | — | SS | ×2 |
| E-C02-029 | 7, 14 | Tokens reported trading on secondary markets far below original value | SRC-049 | "nearly all selling for far less than their original value on the secondary market" | Secondary source | Third-party (citing tracker sites) | RLT-DET | Tracker data not read | SS | ×2 |
| E-C02-030 | 18 | City's motion for a receiver dismissed at a January 2026 hearing; trial scheduled 27 May 2026 | SRC-049 | "before the scheduled trial on May 27" | Secondary source | Third-party (court proceedings as reported) | RLT-DET | Outcome unknown (G-07) | SS | ×2 |
| E-C02-031 | 18 | State housing agency said it was working with RealT on paperwork compliance for affordable-housing properties | SRC-050 | "RealT is a relatively new owner and we are working with them to get paperwork back into compliance," | Secondary source | Third-party (state agency statement as reported) | RLT-DET | — | SS | ×1 |
| E-C02-032 | 18 | Reported risk of fines for not filing property transfer affidavits for 300+ tokenized properties | SRC-050 | "RealT could also face fines for failing to file property transfer affidavits for at least 300 properties it has tokenized" | Secondary source | Third-party | RLT-DET | Possible exposure, not an imposed fine | SS | ×1 |
| E-C02-033 | 20 | *Researcher analysis:* the reported sequence (purchase agreement → token sale → deed transfer later or never) means investors' money was raised before title was secured; the loss from a failed or delayed closing sat with token holders and the operator, not with an escrow condition (none reported) | E-C02-009/011/013/014 | — | Inferred | Researcher analysis | RLT-DET | Based on press only; offering terms unread | AN | — |
| E-C02-034 | 20 | *Researcher analysis:* the operating cost burden (repairs, taxes, code compliance) fell on the per-property structure while distributions continued; once a court redirected rent to repairs, distributions stopped — showing that investor income depended on operational compliance and municipal enforcement, not on the token layer | E-C02-015/022/024/026 | — | Inferred | Researcher analysis | RLT-DET | — | AN | — |

Not used as evidence (UV leads only): search summaries stating that a special fiduciary took control of the Detroit
portfolio in April 2026 and that RealT announced a voluntary liquidation on 2 July 2026; a competitor-authored
comparison page on lofty.ai. → gap G-07.

## 3. Conflicts (ranked)

| ID | Priority | Topic | Version A | Version B | Handling |
|---|---|---|---|---|---|
| CF-01 | **Critical** | Who owns the properties | Company: token holders "are legal owners" (E-C02-010) | Deed records reported to list a third party or show RealT ownership in only three cases (E-C02-011, 014) | Recorded; primary deed and offering documents needed (G-01, G-05). No legal conclusion |
| CF-02 | **High** | Occupancy and income claims | 2% vacancy; 10% return; weekly payouts for nearly every property (E-C02-015, 016) | Reporter cites much higher vacancy and properties not collecting rent | Recorded as reported; data not checked |
| CF-03 | **Medium** | Portfolio size | 408 properties in the complaint; 650+ tokenized properties; ~1,600 units (2025); ~700 homes and buildings (2026) | — | Definitional; never reuse any figure as market evidence |
| CF-04 | **Medium** | Responsibility for conditions | Company blames former managers (E-C02-018) | City rejects that position (SRC-053, single read) | Recorded; for the courts, not this research |
| CF-05 | **Low** | Court name | "Michigan's 3rd Circuit Court" (SRC-050) | "Wayne County Circuit Court" (SRC-052/053) | Likely the same court (*Inferred*); not material |

## 4. Evidence gaps (ranked)

| ID | Priority | HEARTH decision-material? | Gap | Next action |
|---|---|---|---|---|
| G-01 | **Critical** | Yes — what an investor holds | RealT's own terms, offering memoranda, operating agreements, fee schedule and token-holder rights — **realt.co refuses automated access (403)** | Manual browser reading by the researcher |
| G-02 | **Critical** | Yes — failure scenario | What token holders receive in a wind-down/liquidation; role and powers of any fiduciary | Manual reading of Outlier Media's 2026 reports (its robots.txt disallows Claude agents) and of court records |
| G-03 | **High** | Yes — WS-D benchmark | Revenue model and fees (issuance mark-up, management, trading) | G-01 documents |
| G-04 | **High** | Yes — counsel context | Offering basis as stated by RealT and any SEC filings | Manual EDGAR reading only (Q-20) |
| G-05 | **High** | Partly | Primary court filings, TRO text and county deed records | Manual reading of court/county records if publicly accessible |
| G-06 | **Medium** | Partly | Blockchain(s), payout currency, custody model | G-01 documents |
| G-07 | **Medium** | Yes — outcome of the model | Developments after March 2026 (May 2026 payment deadline, 27 May trial, reported fiduciary and liquidation) | Manual reading (G-02) |
| G-08 | **Low** | No | Portfolio outside Detroit | Not needed for HEARTH |

## 5. Official links for manual review
realt.co terms and offering documents (blocked to automated access) · Outlier Media 2026 RealT coverage · Wayne County court docket · Wayne County Register of Deeds.

## 6. Statistics
34 claims (32 sourced + 2 analysis); Levels: IC 6, SS 26, AN 2; Passes ×2 on 27 sourced claims, ×1 on 5. Primary RealT documents read: **0** (access refused).

## Recommendation
Treat RealT as a **failure-mode case study** for the investment path rather than a feature benchmark until G-01/G-02 are
closed manually.

## Evidence
SRC-049 – SRC-054 (press, accessed 2026-11-17); SRC-055 (access record).

## Risks
- All evidence is press reporting; allegations may not be proven. Nothing here is a legal finding about RealT.
- RealT-authored documents may present a different picture.

## Open questions
G-01, G-02 by manual reading; counsel questions R-027 (funds raised before title is secured).
