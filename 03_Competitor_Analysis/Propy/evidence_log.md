# Propy (C-03) — Evidence Log

| Field | Value |
|---|---|
| Competitor ID | C-03 |
| Pathway | A-adjacent — real-estate transaction, title/escrow and on-chain recording infrastructure (category question A-010) |
| Access date | **2026-11-17** (all sources) |
| Retrieval method | Web search + public page-reading agents with URL allow-lists (Q-19 confirmed by HEARTH lead, reported by the researcher). Material quotes re-checked by a second independent read |
| Access restrictions met | propy.com robots.txt returned an HTML page with no directives. **Propy's Terms (read once, as the §6.9 terms check) prohibit automated crawling or querying of its Services** → no further automated reads of propy.com (logged as DH-004); Propy-authored blog/FAQ/fee pages not read. PR Newswire release bodies were not readable verbatim (navigation only) → not used. ALTA's 2025 article is behind a login → not used beyond its headline. globenewswire.com robots.txt refused (403) → not used. coindesk.com disallows Claude agents → not used |
| Evidence character | One primary statement (Terms, ×1); the rest are trade/press reports (T5) of Propy statements |
| Plan | `../batch2_plan.md` §4 (Propy listed for Batch 3) |

Scope code: **PRO-US** (U.S. operations, 2022–2026). Levels: IR · IC · SS · AN · UV. Passes ×2 / ×1.

## 1. Source register

| Source ID | Tier | Publisher | Title | Exact URL | Date shown | Passes |
|---|---|---|---|---|---|---|
| SRC-061 | T5 | American Land Title Association (news) | Propy Launches Blockchain-based Title and Escrow Services | https://alta.org/news-and-publications/news/20220607-Propy-Launches-Blockchain-based-Title-and-Escrow-Services | 2022-06-07 | ×2 |
| SRC-062 | T5 | The Block | Propy's sale of NFT-tied Florida home nets over $650K | https://www.theblock.co/news/web3/2022-02-13-propys-sale-of-nft-tied-florida-home-nets-over-650k-134006 | 2022-02-13 (upd. 02-15) | ×2 |
| SRC-063 | T5 | HousingWire | Propy leans on acquisitions, AI to "modernize" title | https://www.housingwire.com/articles/propy-leans-on-acquisitions-ai-to-modernize-title/ | 2025-10-22 | ×2 |
| SRC-064 | T5 | Pulse 2.0 | Propy: $100 Million Roll-Up Strategy Expands With Boss Law Title Division Acquisition | https://pulse2.com/propy-100-million-roll-up-strategy-expands-with-boss-law-title-division-acquisition | 2026-03-13 | ×2 |
| SRC-065 | T5 | FinTech Global | Propy secures $100m facility to automate real estate closings | https://fintech.global/2026/02/02/propy-secures-100m-facility-to-automate-real-estate-closings/ | 2026-02-02 | ×2 |
| SRC-066 | T2 | Propy, Inc. | Terms and Conditions (read once for the §6.9 terms check) | https://propy.com/browse/terms-and-conditions/ | Effective date per page summary "Mar 5, 2025" (not verbatim) | ×1 (first ~40k of 77k characters verbatim) |
| SRC-067 | — (access record) | PR Newswire; ALTA (2025); GlobeNewswire; CoinDesk | Propy releases (2022 title/escrow; 2024 Coinbase Prime crypto escrow); ALTA 2025 article | prnewswire.com (two releases); alta.org (2025-11-04) | — | Not used: body unreadable / login / 403 / robots |

## 2. Claims

| Claim ID | Dim. | Claim | Source · location | Excerpt (verbatim) | Label | Claim type | Scope | Limitations | Level | Passes |
|---|---|---|---|---|---|---|---|---|---|---|
| E-C03-001 | 1 | Operator: Propy, Inc., a Delaware corporation | SRC-066 §1(A) | "Propy, Inc., a Delaware corporation" | Verified from primary source | Binding/disclosed | PRO-US | Group structure (title subsidiaries) not read | SS | ×1 |
| E-C03-002 | — | Terms prohibit automated crawling/querying of Propy's Services (method constraint) | SRC-066 §7(C) | "You may not automatedly crawl or query the Services for any purpose or by any means" | Verified from primary source | Binding/disclosed | — | Triggers DH-004 | SS | ×1 |
| E-C03-003 | 1, 2 | 2022: launched blockchain-based title and escrow for residential transactions in Florida, Arizona and Colorado | SRC-061 | "launched title and escrow services on blockchain for residential real estate transactions in Florida, Arizona and Colorado." | Secondary source | Third-party (trade news of company announcement) | PRO-US 2022 | Current state footprint unknown (G-03) | SS | ×2 |
| E-C03-004 | 6, 12 | Agents can manage sales on the platform from offer to close (company statement) | SRC-061 | "Agents in these states can manage sales on Propy's platform from offer to close, according to the company." | Secondary source | Self-reported (as reported) | PRO-US 2022 | — | SS | ×1 |
| E-C03-005 | 12, 17 | CEO: smart contracts act as escrow and title is recorded on the blockchain | SRC-061 | "in which smart contracts play the role of the escrow and title is recorded on the blockchain," | Secondary source | Self-reported (CEO quote) | PRO-US 2022 | Which chain and what legal effect not stated (G-02) | SS | ×2 |
| E-C03-006 | 9, 17 | Deed recorded both on chain and with the county | SRC-061 | "the deed being recorded both on the blockchain and with the local county." | Secondary source | Self-reported (Propy Title CEO quote) | PRO-US 2022 | County recording remains the conventional record | SS | ×2 |
| E-C03-007 | 13, 18 | Claim that wire fraud is "virtually impossible" with blockchain | SRC-061 | "With blockchain technology and security, wire fraud is virtually impossible," | Secondary source | Self-reported (marketing claim) | PRO-US 2022 | Unsupported absolute claim (CF-02) | SS | ×2 |
| E-C03-008 | 5 | Self-reported: platform facilitated $4bn of U.S. transactions (2022) | SRC-061 | "its platform has facilitated $4 billion of real estate transactions in the United States." | Secondary source | Self-reported performance | PRO-US 2022 | Not verified; not market evidence | SS | ×2 |
| E-C03-009 | 2 | 2022 plan: title and escrow in all states within 24 months | SRC-061 | "The company plans to make title and escrow services available in all states within 24 months." | Secondary source | Self-reported (plan) | PRO-US 2022 | Delivery not evidenced (G-03) | SS | ×2 |
| E-C03-010 | 8, 17 | First U.S. NFT-linked property sale (Feb 2022) for $653,163 / 210 ETH | SRC-062 | "was sold for $653,163 or 210 ETH" | Secondary source | Third-party | PRO-US 2022 | Single transaction | SS | ×2 |
| E-C03-011 | 8 | Buyer receives an NFT as "digital proof-of-ownership" | SRC-062 | "the owner receives a non-fungible token as digital proof-of-ownership." | Secondary source | Third-party | PRO-US 2022 | Source does **not** say whether the NFT is the deed or an interest in an entity holding the property (G-02) | SS | ×2 |
| E-C03-012 | 17 | Ethereum-based contracts | SRC-062 | "Propy has built its own contracts but runs on the Ethereum blockchain." | Secondary source | Third-party | PRO-US 2022 | Current chain(s) unknown | SS | ×2 |
| E-C03-013 | 1, 18 | Propy operates licensed title and escrow businesses alongside its technology platform (2026) | SRC-064 | "Propy operates licensed title and escrow businesses alongside its technology platform" | Secondary source | Third-party | PRO-US 2026 | Licence list not read (G-03) | SS | ×2 |
| E-C03-014 | 1, 10 | Roll-up of title firms: Delta South Title (Alabama) acquired; Boss Law title division (Florida) described as third acquisition | SRC-064 | "The company previously acquired Delta South Title in Alabama" | Secondary source | Third-party | PRO-US 2026 | — | IC (SRC-065 "second $5m acquisition") | ×2 |
| E-C03-015 | 10 | $100m credit facility from Metropolitan Partners Group; second $5m acquisition completed; $6m LOI | SRC-065 | "The $100m facility has been provided by Metropolitan Partners Group" | Secondary source | Third-party | PRO-US 2026 | Financing described differently across sources (CF-01) | SS | ×2 |
| E-C03-016 | 10 | Acquisition targets reported as firms with $5m–$50m revenue (Oct 2025) | SRC-063 | "targeting firms with $5 million to $50 million in revenue" | Secondary source | Third-party (relaying Propy) | PRO-US 2025 | FinTech Global reports $5m–$20m (CF-01) | SS | ×2 |
| E-C03-017 | 12, 16 | AI escrow officer ("Avery") manages contracts, compliance, communications and fund transfers, traditional and crypto | SRC-063 | "Avery manages contracts, compliance, communications and fund transfers in both traditional and crypto payments." | Secondary source | Self-reported (per release) | PRO-US 2025 | Performance claims unverified | SS | ×2 |
| E-C03-018 | 16 | Claimed ~70% reduction in escrow officers' manual workflow | SRC-063 | "Propy says Avery will eliminate nearly 70% of an escrow officer's manual workflow." | Secondary source | Self-reported performance | PRO-US 2025 | Unverified | SS | ×2 |
| E-C03-019 | 11 | The AI's general information function is free; the escrow-officer function is limited to Propy's own officers and professionals closing with Propy | SRC-063 | "will be available to all consumers and real estate professionals free of charge" | Secondary source | Self-reported (as reported) | PRO-US 2025 | Only pricing statement found; no fee schedule (G-01) | SS | ×2 |
| E-C03-020 | 6, 12 | Platform aims to automate the full closing from offer and escrow deposits to deed recording | SRC-064 | "enabling the company to automate the full closing process from offer and escrow deposits to deed recording" | Secondary source | Third-party | PRO-US 2026 | — | SS | ×2 |
| E-C03-021 | 17 | Blockchain positioned for auditability and settlement security | SRC-065 | "with blockchain technology supporting auditability and settlement security." | Secondary source | Self-reported (relayed) | PRO-US 2026 | — | SS | ×2 |
| E-C03-022 | 3 | Expansion into institutional real-estate clients (CEO) | SRC-064 | "We're excited to expand into the institutional market" | Secondary source | Self-reported | PRO-US 2026 | — | SS | ×1 |
| E-C03-023 | 1, 20 | *Researcher analysis (A-010):* the sources read describe Propy as a **licensed title/escrow operator plus closing-workflow software with on-chain recording**. NFT-linked sales appear as a 2022 capability. **No fractional-investment offering appears in any source read** | E-C03-003–021 | — | Inferred | Researcher analysis | PRO-US | Propy-authored pages unread (DH-004); classification provisional | AN | — |
| E-C03-024 | 10, 11 | *Researcher analysis:* revenue is likely title/escrow fees on closings plus software for agents and brokers. **No fee or price was disclosed** in sources read | E-C03-013/019 | — | Inferred | Researcher analysis | PRO-US | Search leads mention agent subscriptions (UV) | AN | — |

UV leads (search summaries only, not used as evidence): October 2024 crypto escrow with Coinbase Prime custody; "PropyKeys" on-chain address minting on Base (2025); a PRO token with fee discounts.

## 3. Conflicts (ranked)

| ID | Priority | Topic | Version A | Version B | Handling |
|---|---|---|---|---|---|
| CF-01 | **Medium** | Description of the $100m and targets | "$100 million of title company acquisitions"; targets $5m–$50m, CA/TX/FL (SRC-063) | "$100m credit facility" from a named lender; targets $5m–$20m, CA/TX/TN (SRC-065); ALTA deck: private credit + DeFi loans | Recorded; not material to HEARTH |
| CF-02 | **Medium** | Security claim | "wire fraud is virtually impossible" (E-C03-007) | No support given | Marketing claim; never reuse as fact |

## 4. Evidence gaps (ranked)

| ID | Priority | HEARTH decision-material? | Gap | Next action |
|---|---|---|---|---|
| G-01 | **High** | Yes — WS-F cost benchmark | Fees: title/escrow pricing, subscriptions | Manual reading of Propy pages or a quote request (no contact without authorization) |
| G-02 | **High** | Yes — technology relevance | What the on-chain record legally is relative to the county deed; what the 2022 NFT represented | Manual reading; counsel R-030 |
| G-03 | **Medium** | Partly | Current licensed states and underwriters | State insurance regulators' licence lookups (manual) |
| G-04 | **Medium** | Partly | Identity and property verification steps; KYC | Manual reading of Propy documentation |
| G-05 | **Low** | No | Token (PRO) economics | Out of scope |

## 5. Statistics
24 claims (22 sourced + 2 analysis). Primary Propy document read: Terms (partial). All other evidence is trade press or press.

## Recommendation
Treat Propy as a **technology and provider comparable** for title, escrow and closing workflow (WS-F), not as an
operating-model competitor. Revisit after manual reading of its fee and product pages.

## Evidence
SRC-061 – SRC-066 (accessed 2026-11-17).

## Risks
Most capability statements are Propy's own claims relayed by trade press; none were independently tested.

## Open questions
G-01, G-02; R-030.
