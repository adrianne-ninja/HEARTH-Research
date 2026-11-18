# Arrived (C-09) — Evidence Log

| Field | Value |
|---|---|
| Competitor ID | C-09 |
| Pathway | A — Fractional real-estate investment (methodology v1.2 §10.2) |
| Access date | **2026-11-17** |
| Retrieval method | Web search + page-reading agents with URL allow-lists; the regulator PDF was saved by the fetch tool and its text extracted **locally** (offline script, no further request). Material quotes re-checked by a second independent read where a web page was used |
| Access restrictions met | **Arrived's Terms of Service §7.7 prohibit using "any robot, spider or other automatic device…to access the Services"** (read once as the §6.9 terms check) → no further automated reads of arrived.com or help.arrived.com (DH-005); offering circulars are on SEC EDGAR → automated access excluded (Q-20); techcrunch.com disallows Claude agents; nationalmortgageprofessional.com returned 403; the DFI web listing returned 404 (the order PDF itself was read) |
| Evidence character | One **regulator record (T1)**, Arrived's terms (T2, ×1), and two trade/press articles (T5). Company-authored product, fee and help pages not read |

Scope code: **ARV-US** (U.S., 2020–2025). Levels: IR · IC · SS · AN · UV. Passes ×2 / ×1 (×1-L = local text extraction of the saved PDF).

## 1. Source register

| Source ID | Tier | Publisher | Title | Exact URL | Date shown | Passes |
|---|---|---|---|---|---|---|
| SRC-075 | T1 | Washington State Department of Financial Institutions, Securities Division | Consent Order S-24-3840-24-CO01 (Arrived Holdings, Inc. and seven affiliated LLCs) | https://dfi.wa.gov/documents/securities-orders/S-24-3840-24-CO01.pdf | Entered 2025-05-28 | ×1-L |
| SRC-076 | T5 | Pulse 2.0 | Arrived Raises $27 Million And Launches Real Estate Stock Market Platform | https://pulse2.com/arrived-raises-27-million-and-launches-real-estate-stock-market-platform | 2025-11-13 | ×2 |
| SRC-077 | T5 | HousingWire | Seattle's Arrived Homes riding rising rental-property wave | https://www.housingwire.com/articles/seattles-arrived-homes-riding-rising-rental-property-wave/ | 2022-07-05 | ×2 |
| SRC-078 | T2 | Arrived Holdings, Inc. | Terms of Service (terms check only) | https://arrived.com/terms-of-service | "Last updated on December 22, 2020" | ×1 |
| SRC-079 | — (access record) | Various | dfi.wa.gov listing page (404); nationalmortgageprofessional.com (403); techcrunch.com (robots); arrived.com / help.arrived.com (terms, DH-005); SEC EDGAR (Q-20) | — | — | Not used |

## 2. Claims

| Claim ID | Dim. | Claim | Source · location | Excerpt (verbatim) | Label | Claim type | Scope | Limitations | Level | Passes |
|---|---|---|---|---|---|---|---|---|---|---|
| E-C09-001 | 1, 2 | Operator Arrived Holdings, Inc.; services for U.S. residents only, in states where it or its broker-dealers are registered; Washington law | SRC-078 | "available for residents of the United States only in the states where we or our authorized broker-dealer(s) are registered" | Verified from primary source | Binding/disclosed | ARV-US | Terms dated 2020 | SS | ×1 |
| E-C09-002 | — | Terms prohibit automated access (method constraint; DH-005) | SRC-078 §7.7 | "Use any robot, spider or other automatic device, process or means to access the Services for any purpose;" | Verified from primary source | Binding/disclosed | — | — | SS | ×1 |
| E-C09-003 | 1, 6 | Regulator: Arrived Holdings owns and operates the Arrived Platform, through which affiliated issuers offer property investments | SRC-075 ¶1 | "owns and operates an online investment platform, the Arrived Platform, at https://arrived.com" | Verified from primary source | Binding/disclosed (regulator findings, consented) | ARV-US | — | IR | ×1-L |
| E-C09-004 | 8, 9 | **Ownership structure:** each issuer is a Delaware LLC whose individual series own individual properties | SRC-075 ¶2 | "in the business of permitting public investment in individual real estate properties that are owned by individual series of the company." | Verified from primary source | Binding/disclosed (regulator findings) | ARV-US | Series-level rights not read (G-02) | IR | ×1-L |
| E-C09-005 | 8 | Since about 2021, issuers have offered series membership interests or common shares | SRC-075 ¶9 | "the Arrived Issuers have offered series membership interests or common shares in residential real estate property investments via the Arrived Platform." | Verified from primary source | Binding/disclosed | ARV-US | — | IR | ×1-L |
| E-C09-006 | 18 | Offerings made under Regulation A, Tier 2 | SRC-075 ¶10 | "offerings are conducted pursuant to Regulation A of the Securities Act of 1933" | Verified from primary source | Binding/disclosed | ARV-US | Offering circulars unread (G-01) | IR | ×1-L |
| E-C09-007 | 10 | First series qualified 17 Feb 2021 at $10.00 per membership interest | SRC-075 ¶14 | "The offering price was $10.00 per membership interest" | Verified from primary source | Binding/disclosed | ARV-US 2021 | — | IR | ×1-L |
| E-C09-008 | 5 | Scale indicator: Arrived Homes' Feb 2024 post-qualification amendment proposed a maximum offering of $66,942,223 | SRC-075 ¶20 | "proposes a maximum offering size of $66,942,223.00 with 6,694,222 maximum membership interests" | Verified from primary source | Binding/disclosed | ARV-US 2024 | Maximum, not amount sold | IR | ×1-L |
| E-C09-009 | 18 | **Washington consent order (28 May 2025):** issuers did not make required state notice filings for Reg A Tier 2 offerings; cease and desist; $40,000 fine plus $343.75 costs, jointly and severally | SRC-075 | "shall be jointly and severally liable for and shall pay a fine in the amount of $40,000.00." | Verified from primary source | Binding/disclosed (consent order) | ARV-US (Washington) | **No "neither admit nor deny" wording found in the extracted text** (extraction partial — G-06). Recorded as a consent order; no further characterization (§7.2) | IR | ×1-L |
| E-C09-010 | 3, 13 | Minimum $100; up to just under 10% of a home's price (2022) | SRC-077 | "invest in these LLCs via Arrived Home's platform for as little as $100 and up to just under 10% of a home's price." | Secondary source | Third-party (reporter) | ARV-US 2022 | — | IC (SRC-076 "$100") | ×2 |
| E-C09-011 | 2, 13 | Reg A used to open the platform to non-accredited investors (CEO) | SRC-077 | "We went through the process with the SEC [Regulation A qualification and related public filings] so that anyone can invest," | Secondary source | Self-reported (CEO quote) | ARV-US 2022 | Bracketed text inserted by the publisher | IC (SRC-075 Reg A) | ×2 |
| E-C09-012 | 9 | **Sourcing:** Arrived acquires homes itself — about 30 per month in 2022 — and is selective | SRC-077 | "on a pace of acquiring about 30 single-family rental properties per month" | Secondary source | Third-party | ARV-US 2022 | — | SS | ×2 |
| E-C09-013 | 9 | Selectivity claim: offers on about 0.1% of properties underwritten | SRC-077 | "I think we make offers on about .1% of the properties we underwrite." | Secondary source | Self-reported | ARV-US 2022 | — | SS | ×2 |
| E-C09-014 | 9, 10 | Debt financing: a $100m credit facility (2022) | SRC-077 | "lined up a $100 million credit facility" | Secondary source | Third-party | ARV-US 2022 | Use (e.g., pre-funding acquisitions) not stated | SS | ×2 |
| E-C09-015 | 10, 11 | Revenue described as primarily management and related services (2022) | SRC-077 | "derived primarily from providing management and related services for its portfolio of some 125 investment properties" | Secondary source | Third-party | ARV-US 2022 | **No fee schedule read** (G-03); search leads conflict | SS | ×2 |
| E-C09-016 | 12 | Dividends reported at 3–7% annualized (2022, CEO) | SRC-077 | "we've been ranging between 3% to 7% annualized dividends, depending on the market," | Secondary source | Self-reported performance | ARV-US 2022 | Not current; frequency not stated (G-04) | SS | ×2 |
| E-C09-017 | 7 | 2022 liquidity plan: quarterly share buy-backs (redemption program) | SRC-077 | "it's more of a redemption program, where four times per year we'll buy back the shares at the current share price" | Secondary source | Self-reported (plan) | ARV-US 2022 | Current terms unread | SS | ×2 |
| E-C09-018 | 7, 16 | Nov 2025: peer-to-peer secondary market launched; 57,000+ orders in first three weeks | SRC-076 | "investors can buy and sell shares of rental properties directly with others" | Secondary source | Third-party (company announcement) | ARV-US 2025 | Order count company-reported; trading rules unread (G-05) | SS | ×2 |
| E-C09-019 | 5 | Self-reported scale (2025): 850,000+ investors joined, $300m+ invested; 550 properties in 65 cities | SRC-076 | "More than 850,000 investors have already joined Arrived, collectively investing over $300 million in assets" | Secondary source | Self-reported performance | ARV-US 2025 | "Joined" ≠ invested | SS | ×2 |
| E-C09-020 | 9, 14, 20 | *Researcher analysis:* Arrived **acquires and underwrites the properties itself** (with debt facilities) and then sells series interests, so the operator carries acquisition and inventory exposure until a series is sold | E-C09-004/012/014 | — | Inferred | Researcher analysis | ARV-US | Unsold-series handling unread (G-02) | AN | — |
| E-C09-021 | 17, 20 | *Researcher analysis:* no blockchain or token appears in any source read. The customer proposition — $100 entry, rental income, redemption and a secondary market — is delivered through Reg A securities, series LLCs and conventional records → **blockchain is not necessary for this value proposition** (for technical verification) | E-C09-004/006/010/018 | — | Inferred | Researcher analysis | ARV-US | Absence in the sources read | AN | — |

UV leads (search summaries, not used): a quarterly asset-management fee (~0.15%) and sourcing fees; quarterly
dividends; 2025 realized dividend averages of 3–4%; a six-month minimum holding period and monthly trading windows on
the secondary market.

## 3. Conflicts (ranked)

| ID | Priority | Topic | Version A | Version B | Handling |
|---|---|---|---|---|---|
| CF-01 | **Medium** | Fees | 2022: revenue "primarily from providing management and related services" | Search leads: AUM fee ~0.15%/quarter; sourcing fees; earlier 1%/year (UV) | Binding fee schedule needed (G-03) |
| CF-02 | **Low** | Investor count definition | "850,000 investors have already joined" (2025) | 2022: "100,000 people subscribed and about 10,000 individuals… started to make investments" (single read) | Definitional; never reuse as market evidence |

## 4. Evidence gaps (ranked)

| ID | Priority | HEARTH decision-material? | Gap | Next action |
|---|---|---|---|---|
| G-01 | **High** | Yes | Offering circular terms: investor rights, sponsor fees, conflicts | Manual EDGAR reading (Q-20) |
| G-02 | **High** | Yes — exposure | What happens if a series does not fully sell; who holds unsold interests | Offering circular (manual) |
| G-03 | **High** | Yes — WS-D benchmark | Binding fee schedule | Manual reading |
| G-04 | **Medium** | Partly | Current distribution frequency and policy | Manual reading |
| G-05 | **Medium** | Partly | Secondary-market rules (windows, holding periods, broker-dealer/ATS role) | Manual reading |
| G-06 | **Medium** | No | Full consent order text (extraction partial) | Manual reading of the PDF |
| G-07 | **Medium** | Partly | Property management model and related parties | Manual reading |

## 5. Statistics
21 claims (19 sourced + 2 analysis). Regulator record: 7 claims (IR). Arrived-authored pages: terms only.

## Recommendation
Use Arrived as the **non-token benchmark** for the investment path: it shows the same customer proposition as Lofty and
RealT delivered with Reg A securities and conventional records — and that state notice filings are a real compliance task.

## Evidence
SRC-075 – SRC-078 (accessed 2026-11-17).

## Risks
Press figures are company-reported; the regulator PDF was extracted partially.

## Open questions
G-01 – G-03; R-032.
