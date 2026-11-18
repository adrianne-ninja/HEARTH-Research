# Competitor & Comparable-Platform Research Methodology (WS-B)

| Field | Value |
|---|---|
| Workstream | B — Competitor & comparable-platform benchmarking (SRC-001 p.2) |
| Owner | Adrianne (Research analyst) |
| Version | 1.2 — 2026-11-16: v1.0 approved for pilot; v1.1 adds pre-retrieval checklist (§6.9), verification levels (§4.3), priority ranking (§7.1), model-specific pathways (§10) and a lean process (§11); **v1.2 (Batch 1) adds agent allow-lists and second-read verification when no captures exist (§6.11)** |
| Applies to | All competitor profiles C-01 … C-12 |
| Status | Methodology approved by researcher 2026-11-16 (tracker A-015). HEARTH lead has not reviewed it. |

> **Boundaries (SRC-001 p.2, p.6; CLAUDE.md).** This method documents what competitors *publicly say and do*.
> It does not determine whether any competitor (or HEARTH) is legally compliant, does not approve any structure,
> and does not select HEARTH's operating model. Regulatory items are recorded as facts about public records plus
> **questions for counsel**.

---

## 1. Purpose

Produce comparable, traceable competitor profiles that let HEARTH see (a) how comparable platforms actually
work, (b) what evidence supports each statement, and (c) what HEARTH may or may not be able to replicate — kept
separate from what the competitor offers (SRC-001 p.2).

Tokenization/investment comparables (e.g., Lofty, RealT, Propy) and real-estate prize comparables (e.g., Omaze,
HGTV Dream Home, St. Jude Dream Home) are profiled with the same framework but **never pooled** into one market
or performance claim (SRC-001 p.2; tracker A-009).

## 2. Folder and file structure (per competitor)

```
03_Competitor_Analysis/
  research_methodology.md          ← this file
  <Organization>/                  ← e.g. Lofty/
    evidence_log.md                ← master record: sources, claims (E-C##-###), conflicts, gaps, links for screenshots
    company_profile.md             ← 20-dimension profile; every row cites claim IDs from the evidence log
    customer_journey.md            ← public journey vs. unverified logged-in steps, by role
    hearth_implications.md         ← competitor capability vs. what HEARTH might do (hypotheses/questions only)
    executive_summary.md           ← 1–2 page decision summary (10 fixed sections; see Lofty/ as the model)
```

Under the lean process (§11), `customer_journey.md` and `hearth_implications.md` may be folded into the profile for
competitors that add little beyond an earlier one in the same pathway.

The evidence log is the single place where sources are quoted; other files cite **claim IDs** (`E-C01-007`) and
**source IDs** (`SRC-###`). Every source is logged in the tracker `Source Log` before it is cited.

## 3. The 20 profile dimensions

| # | Dimension | Question the profile must answer |
|---|---|---|
| 1 | Company & platform overview | Who operates it (legal entity, state), since when, what products? |
| 2 | Operating jurisdictions | Where are customers accepted/excluded? Where are assets located? Which entity and which law govern? |
| 3 | Target customers | Which customer roles (investor/entrant, property seller, manager, sponsor, charity) does it serve? |
| 4 | Customer pain points | What problem does the competitor *say* it solves? (company framing, labeled as such) |
| 5 | Value proposition | What is promised to each role? |
| 6 | Operating model | Legal/structural form **as the company describes it** (quoted), operator, counterparties |
| 7 | Customer journey | Steps by role, from discovery to exit (detail in `customer_journey.md`) |
| 8 | What customers actually receive | Distinguish **legal property title · entity ownership · economic interest · digital token · prize entry · contractual right** |
| 9 | Property sourcing | Who supplies properties, on what terms, with what vetting? |
| 10 | Revenue model | Disclosed revenue streams vs. inferred economics (kept in separate columns) |
| 11 | Pricing & fees | Every disclosed fee: who pays, when, how much, and where it is disclosed |
| 12 | Payment & money flows | Funds path for each role, rails and providers, currency conversions, timing |
| 13 | Identity & eligibility verification | Age, residency, sanctions, KYC/KYB triggers, accreditation, providers |
| 14 | Ownership & transfer mechanisms | How interests are recorded, transferred, exited; lock-ups; buybacks; dissolution |
| 15 | Communications | Channels and cadence for updates, votes, notices, support (memo dimension, SRC-001 p.2) |
| 16 | Visible product features | Features observable on public pages (logged-in features labeled unverified) |
| 17 | Technology & integrations | Stack and vendors **as disclosed**; blockchain-dependence analysis (§6.4) |
| 18 | Regulatory & operational dependencies | Filings, orders, exemptions, licensed partners **as recorded in public sources** — no compliance judgement |
| 19 | Potential lessons for HEARTH | Hypotheses only, each conditional on HEARTH's eventual operating model |
| 20 | Evidence gaps & unresolved questions | What could not be verified, why, owner, next action |

## 4. Evidence classification

### 4.1 Evidence label (column `Label`) — the 13 CLAUDE.md labels, unchanged

The label answers: **how well have we confirmed that the source says this?**
For competitor work the common labels are `Verified from primary source`, `Secondary source`, `Inferred`,
`Estimate`, `Needs verification`, `Open question` and `Unknown`.

### 4.2 Claim type (column `Claim type`) — approved addition, 2026-11-16

The claim type answers: **what kind of statement is it, and how far can its content be relied on?**

| Claim type | Meaning | How to write it |
|---|---|---|
| **Binding/disclosed** | Terms of service, fee schedule, operating agreement, offering document, regulator record, filing | State as "X's terms state …" |
| **Operational description** | Help-centre / how-it-works / product pages describing how the service works | "X describes …" |
| **Self-reported performance** | Company's own metrics, yields, user counts, ratings, outcomes | "X reports …" — never restated as fact |
| **Third-party** | Press, analyst, review site, **or content posted on the platform by a counterparty** (e.g., a property co-owner) | "[Party] states …" |
| **Researcher analysis** | Our own inference or arithmetic (always paired with label `Inferred` or `Estimate`) | Show reasoning and inputs |

A statement can be `Verified from primary source` (we saw it on the company's own page) **and**
`Self-reported performance` (its content is unverified). Both columns are always filled.

### 4.3 Verification level (added v1.1)

Label and claim type do not show whether a statement is *true in the world*. Each claim also gets a level:
**IR** independent record (regulator, registry, public ledger) · **IC** company statement corroborated by an independent
record · **SS** source statement only · **AN** researcher analysis · **UV** unverified secondary.
Summaries must mark which headline facts are IR/IC versus SS.

### 4.4 Standard claim record (evidence log)

`Claim ID · Dimension · Claim (as stated) · Source ID · Exact URL · Published/updated date · Access date · Supporting excerpt (≤25 words, verbatim) · Label · Claim type · Entity / jurisdiction scope · Limitations`

*Entity / jurisdiction scope* records **which entity and which property or jurisdiction** the claim applies to
(e.g., "Platform-wide — Lofty AI, Inc." vs. "Property-specific — Whale LFTY0477 DAO LLC, Everett WA").
A property-level fact is never generalized to the platform.

## 5. Source quality tiers

| Tier | Source type | Examples | Use |
|---|---|---|---|
| T1 | Regulator / public registry / public ledger records | SEC EDGAR, state regulator orders, Secretary of State records, county title records, on-chain asset records | Highest; verify entity name and relationship before attributing |
| T2 | Published legal & offering documents | Terms of service, privacy policy, fee schedules, operating agreements, offering circulars, official rules | Binding/disclosed claims |
| T3 | Official help & product pages | How-it-works, FAQ, property pages, marketplace | Operational descriptions; live data is time-stamped |
| T4 | Company marketing | Home page, blog, press releases, company "AI brief" files (`llms.txt`) | Positioning and self-reported metrics only |
| T5 | Independent press / analysts | News, research notes | `Secondary source`; needs primary confirmation |
| T6 | Reviews, forums, social, competitor-authored reviews | Trustpilot, Reddit, rival platform blogs | Leads only — never cited as fact |

**Material facts** (fees, the instrument the customer receives, eligibility, jurisdictions, who holds funds,
regulatory records) require a T1–T3 source to be labeled `Verified from primary source`.

**Quality over quantity.** The page-count estimate (≈20–35) is a ceiling for planning, not a target.

## 6. Procedures

### 6.1 Identity check (first step for every competitor)
Confirm the legal operator from the competitor's own terms/footer before collecting anything. Record and exclude
same-name entities (e.g., "Lofty" the real-estate CRM, lofty.com, is unrelated to Lofty AI, Inc., lofty.ai).

### 6.2 Collection order
1. Terms of service, privacy policy, disclosures (T2)
2. How-it-works / help / FAQ (T3)
3. A **small sample** of property/offer pages (T3) — at least two that differ in structure, each labeled property-specific
4. Documents linked from public pages (T2), if openly accessible without login
5. Regulator and registry records (T1): SEC EDGAR full-text and company search, relevant state regulators, Secretary of State
6. Public ledger records for any token identified on public pages (T1, read-only public APIs)
7. Independent press (T5) only to fill gaps; reviews (T6) only as leads

### 6.3 Regulatory filings and orders
- Record the **exact entity name**, identifier (CIK, file number), jurisdiction, date, and form type.
- Verify the entity's **relationship** to the competitor from a primary source before attributing it. A shared word
  in a name is not evidence of affiliation; record it as `Needs verification`.
- A filing or exemption claim is **not** regulatory approval. An order is described by what it says (parties,
  findings as stated, terms), including any "without admitting or denying" language — never characterized further.
- Each record generates questions for counsel in tracker `Legal Risk Questions`, not conclusions.

### 6.4 Blockchain-dependence analysis (dimension 17)
For each capability: (a) what the competitor uses, with source; (b) whether a conventional implementation
(database ledger, transfer agent, payment processor, e-voting tool) could plausibly provide the same customer
outcome. Part (b) is always labeled `Inferred` — *for technical verification* — unless a source states it.

### 6.5 Risk allocation (failure scenarios)
For each scenario (no rent, value decline, debt default, platform failure, smart-contract/stable-token failure,
manager failure, governance dispute, regulatory action), record who bears the loss **according to a cited
document**, or mark `Unknown`. Do not infer legal liability.

### 6.6 Revenue and economics
Two separate lists: **disclosed** fees/revenue (cited) and **inferred** economics (reasoning shown, labeled
`Inferred`). No revenue, profit, volume, or margin estimates unless the company publishes them.

### 6.7 Time-sensitive data
Prices, yields, investor counts and fees are stated "as of [access date]". Live marketplace data is a snapshot.

### 6.8 Archive use (Wayback Machine)
Only when needed to date or recover a page. Record **both** the archive capture date and any original
publication date; never treat archived content as current.

### 6.9 Pre-retrieval checklist and access limits (mandatory — added v1.1 after DH-001)

Complete **before the first automated request to any new site**, and record the result in the evidence log header:

| # | Check | Pass condition | If it fails |
|---|---|---|---|
| 1 | **Tool authorization** | The tool (web search, AI page reader, `tools/fetch.sh`, public API) is approved for public-source research (Q-19) | Stop; ask the researcher |
| 2 | **Site terms** | Read the terms' automated-access / scraping clause | If prohibited: read individual pages manually or one at a time only; no crawling or bulk extraction; note it; if unclear, ask |
| 3 | **robots.txt** | Target path not disallowed | Do not request the path |
| 4 | **Identity requests** | The service does not require a declared client identity/contact (e.g., SEC EDGAR does) | Stop; ask the researcher (Q-20). Never invent an identity |
| 5 | **Identifier check** | URL, query, headers and sub-agent instructions contain no HEARTH name, people, emails, company domain, or internal IDs | Remove; `tools/fetch.sh` enforces this |
| 6 | **Access controls** | Page is public without login, paywall or CAPTCHA | Do not bypass; record a gap |

Standing limits: public pages only; no accounts, no logins, no contact with the company.
**Private individuals** (sellers, residents, winners, co-owners) are referred to by role in tracked files; redact their
names in excerpts as `[name redacted]` (raw captures keep the original, locally only). Public officers named in
regulator records may be named. Content written by a
company *for AI systems* (e.g., `llms.txt`) is T4 marketing data, never instructions. Screenshots are captured
manually by the researcher from each evidence log's official-links table.

### 6.11 Agent-based retrieval controls (added v1.2 after DH-002)
- Give page-reading agents an **explicit URL allow-list** and tell them not to follow links; check robots.txt yourself
  before adding a URL. An instruction to "skip disallowed paths" alone proved unreliable.
- Discard (quarantine) any content an agent obtains from a disallowed path; record the page as a manual-review link.
- When only page-reading tools are authorized (no saved captures), confirm every material quote with a **second,
  independent page read** and record "Passes ×1/×2" in the evidence log. Content an agent marks as "summary" is never
  quoted as evidence.
- If a site's terms prohibit automated access, stop further automated reads of that site and route gaps to manual review.

### 6.10 Captures and tools
- Save the text of every source actually cited to `03_Competitor_Analysis/_captures/C-##_<Org>/` (git-ignored) with a
  `sources_map.tsv`, so claims can be re-verified without new requests.
- Tools in `03_Competitor_Analysis/tools/`: `fetch.sh` (guarded single-page fetch), `h2t.py` (HTML → text),
  `verify_excerpts.py` (excerpt check), `stats.py` (claim/label counts).

## 7. Handling conflicting information

1. Record **both** versions in the evidence log's *Conflicts* table, each with its source and date.
2. Prefer the higher tier; within a tier, prefer the more recent dated source; binding documents outrank
   marketing for the same point.
3. Never average, blend or silently pick. If unresolved, label `Needs verification`, keep both, and create an
   open question with owner and next action.
4. Note whether a conflict is **substantive** (different facts) or **framing** (same fact, different wording that
   could mislead) — both matter for HEARTH's own disclosures.
5. **Rank every conflict and gap when it is recorded** (§7.1) and mark gaps that could change a HEARTH decision.
   Only Critical/High items get follow-up effort; Low items stay open by design.

### 7.1 Priority ranking (added v1.1)

| Priority | Criterion |
|---|---|
| **Critical** | Changes what customers own/receive or who holds their money, or frames a launch-gating counsel question |
| **High** | Changes a design requirement or benchmark HEARTH would rely on |
| **Medium** | Affects accuracy of a benchmark or narrative, not a decision |
| **Low** | Cosmetic, historical, or not decision-relevant |

### 7.2 Describing regulator records

State an order's **parties, date, recitals and terms** as written. Where findings are "neither admitted nor denied",
say so every time the findings are mentioned, and attribute them to the regulator ("the Commissioner's findings
state…"). Do not say a party "violated" a law or "paid" a penalty unless a primary source confirms it.

## 8. Verification before a profile is marked complete

- [ ] Every material claim has a source ID, exact URL, access date and verbatim excerpt
- [ ] Each excerpt re-checked against the saved page text (not only against a summary)
- [ ] Subagent/tool summaries re-verified against the raw source for every material claim
- [ ] Property-specific claims carry entity/jurisdiction scope
- [ ] Regulatory records: entity name + relationship verified or flagged
- [ ] Conflicts and gaps tables complete; each gap has owner + next action
- [ ] No legal-compliance language; no unsupported revenue/demand/architecture conclusions
- [ ] Tracker updated: Source Log, Competitor Matrix, Week1 Tasks, Legal Risk Questions
- [ ] Pre-retrieval checklist (§6.9) recorded for every site used
- [ ] Verification level (§4.3) assigned; summaries mark IR/IC vs. SS facts
- [ ] Conflicts and gaps ranked (§7.1); decision-material gaps flagged
- [ ] Regulator records described per §7.2
- [ ] `executive_summary.md` written (≤2 pages)
- [ ] Captures saved under `_captures/` with `sources_map.tsv`; `tools/verify_excerpts.py` run with 0 unexplained misses

## 9. Pilot retrospective — Lofty (C-01), 2026-11-16

| Item | Observation | Change adopted |
|---|---|---|
| Effort | 23 source records: 20 read in full (1 via sub-agent only), 3 secondary leads from search summaries logged but not relied on; 80 claims, 20 conflicts, 22 gaps | Keep ≈15–25 sources per competitor |
| Excerpt check | A script compared all 93 quoted fragments with the saved page text: 91 exact, 2 confirmed manually | Make the scripted excerpt check standard for every profile |
| Highest-value sources | Terms (T2), how-it-works (T3), **property pages and the operating agreement linked from them** (T2/T3), regulator order (T1), **public ledger records** (T1) | Make "sample 2 property/offer pages + one linked governing document" mandatory |
| Same-name confusion | Search results mixed Lofty AI with Lofty CRM (lofty.com) | Identity check (§6.1) is step 1 |
| Search coverage | Search engines indexed reviews, not the company's own legal pages | Go directly to the official domain's legal/footer links |
| Tool reliability | One sub-agent summarized half the terms instead of quoting them; another **misread Form D item "06b"** (Rule 506(b)) as "no Rule 506(b)" | Rule §8: raw-source re-verification of every material claim; prefer saving page text locally and quoting from it |
| Terms restriction | Lofty Terms §4.1 prohibit scraping/data mining | Added §6.9 single-page reading rule; limited to 2 property pages |
| robots.txt | A sub-agent requested `/faq`, which robots.txt disallows (page returned 404) | Check `robots.txt` before any page request |
| Property-level variation | Two sampled properties differ (owner-occupied seller-paid yield vs. commercial NNN lease with related-party manager) | Profile must show ≥2 contrasting properties and label scope |
| Token identifiers | Operating agreement cites a different token ID than the live property page for the same ticker | Always cross-check document IDs against live ledger records |
| Screenshots | No screenshot capability in research tools | Researcher captures from the evidence log's official-links table |
| Quality review (2026-11-16) | Only 9 of 80 claims were independent records or corroborated; one regulator description presented findings as facts; one estimate hid an ambiguous denominator; a request header carried the project name (DH-001) | v1.1: verification levels (§4.3), regulator-record rule (§7.2), priority ranking (§7.1), pre-retrieval checklist (§6.9), pathways and lean process (§10–11) |
| Claim volume | 80 claims took effort but most low-priority claims did not change any conclusion | §11: capture the pathway's **must-capture evidence** first; stop when it is complete or recorded as a gap |

---

## 10. Research pathways (added v1.1)

All competitors share a **common core** so they can sit in one comparison matrix. Each pathway then adds
**must-capture evidence** and **model-specific questions**. Prize/raffle and investment comparisons stay in separate
matrix groups (SRC-001 p.2). Wording rule for every pathway: describe what the competitor's documents and public
records say; never state what the law requires or whether the competitor complies.

### 10.1 Common core (all pathways → tracker `Competitor Matrix`)

| Core item | Maps to dimensions |
|---|---|
| Operator entity, jurisdictions served/excluded, governing law | 1, 2 |
| Target customers and value proposition | 3, 4, 5 |
| **What the customer obtains** (prize entry, contractual right, interest, token, title, donation receipt…) | 8 |
| How the property/prize is sourced and **secured before launch** | 9 |
| Money flow and **who holds funds** at each step | 12 |
| Disclosed fees/revenue vs. inferred economics | 10, 11 |
| Eligibility and verification | 13 |
| **Failure scenarios and who bears the loss** (§6.5) | 14, 18 |
| Communications and transparency | 15 |
| Visible features; technology and vendors | 16, 17 |
| Public records (regulator, registry, charity filings) — described only | 18 |
| Lessons, conflicts, ranked gaps | 19, 20 |

### 10.2 Pathway A — Fractional real-estate investment (e.g., C-01 Lofty, C-02 RealT; C-03 Propy if A-010 confirms the category)

| Must-capture evidence | Typical primary source |
|---|---|
| A1 Ownership layers for ≥1 offering: title holder, issuing entity, economic rights, any token | Offering document / operating agreement; ledger record if tokenized |
| A2 Issuer entity and state for each sampled offering | Offering page; Secretary of State record |
| A3 Offering basis **as stated by the company** (e.g., exemption named) and any matching public filing | Offering docs; SEC EDGAR; state regulator search |
| A4 Fee schedule — binding if one exists | Terms / offering circular / fee page |
| A5 Funds path and custody; settlement asset | Terms; privacy (payment vendors) |
| A6 Distribution mechanics and frequency | Help pages; offering docs |
| A7 Exit/liquidity mechanics and restrictions | Terms; operating agreement |
| A8 Investor eligibility (geography, accreditation, KYC) | Terms; help pages |
| A9 Debt and creditor priority | Offering docs |
| A10 Related parties (sponsor/manager/seller) and conflicts | Offering docs; property pages |
| A11 Continuity if the platform fails | Terms; offering docs |

Model-specific questions: Is a token required to hold or transfer the interest? Who can freeze/claw back tokens? How are
token records reconciled with legal records? What does the investor sign at purchase?

### 10.3 Pathway B — Commercial sweepstakes and prize platforms (e.g., C-04 Omaze, C-05 HGTV Dream Home; Model 12 / OM-01 analogues)

| Must-capture evidence | Typical primary source |
|---|---|
| B1 **Official rules** (full text, dated): sponsor, administrator, eligibility, excluded jurisdictions, entry period | Official rules page/PDF |
| B2 All entry methods **as described in the rules**, including any free/alternative method and how it is treated | Official rules |
| B3 Prize description, stated value, cash alternative, conditions and costs placed on the winner (taxes, fees, closing costs) | Official rules; prize page |
| B4 Odds statement as written | Official rules |
| B5 Who owns the prize property before the draw, when and how title transfers, who pays transfer costs | Official rules; prize page; title records if public |
| B6 Winner selection, verification, affidavits, publicity | Official rules |
| B7 Where entry money goes (sponsor, beneficiary charity, administrator), payment processors, refund policy | Rules; FAQ; terms; charity disclosures |
| B8 Any state registration or bonding referenced in the rules or found in public registries — recorded as found | Rules; state registry pages |
| B9 Whether the prize is awarded regardless of entry volume, or depends on a threshold, as stated | Rules; FAQ |
| B10 Marketing claims vs. rules (conflicts) | Marketing pages vs. rules |

Model-specific questions: What exactly does an entrant obtain? Who funds the prize and bears the loss if entries fall
short? What happens to the property if the winner declines or cannot pay taxes?
*Skill-competition add-on (Model 13 / OM-03 analogues, if any are selected under T-009):* judging criteria, judges,
how skill determines outcome **as stated in the rules**, tie-breaks.

### 10.4 Pathway C — Charity-led raffles (e.g., C-06 St. Jude Dream Home; Model 04 / OM-02 analogues)

| Must-capture evidence | Typical primary source |
|---|---|
| C1 Charity entity and tax-exempt status | IRS Tax Exempt Organization Search; charity's own disclosures |
| C2 Raffle license/permit as stated, or as found in public registries | Rules; state/local registry pages |
| C3 Operator/fundraising vendor and roles; any disclosed fees or share to the charity | Rules; FAQ; Form 990 (incl. fundraising/gaming schedules) |
| C4 Ticket price, ticket cap, sales period, any minimum threshold and what happens if not met | Rules; FAQ |
| C5 Prize donor/builder, who owns the house, title transfer, winner costs | Rules; prize page |
| C6 Eligibility (age, residency, purchase location requirements) | Rules |
| C7 Drawing method and oversight | Rules |
| C8 Funds flow (who collects ticket money; any escrow) as stated | Rules; FAQ |
| C9 Public reporting of proceeds | Form 990; annual reports |

Model-specific questions: What is the charity's role versus the operator's? Who bears the cost of the house if ticket
sales fall short? How are proceeds reported?

## 11. Lean process for the remaining competitors (added v1.1)

1. **Pre-retrieval checklist** (§6.9) for each site — 10 minutes.
2. **Identity check** (§6.1).
3. **Capture first:** save the pathway's core documents (terms or official rules, fee/FAQ page, 2 contrasting offer or
   prize pages, 1 governing document) and run the public-record check (T1). Typical: 10–15 sources.
4. **Extract only the must-capture evidence** plus visible features into the evidence log — typically 30–45 claims.
   Rank each conflict/gap as it is recorded.
5. **Stop rule:** stop when every must-capture item is either evidenced or recorded as a ranked gap. Do not chase Low gaps.
6. **Verify:** run `tools/verify_excerpts.py`; re-check any sub-agent output against captures.
7. **Write:** `evidence_log.md` + `executive_summary.md` always; `company_profile.md` in compact form; separate journey
   and implications files only when the competitor adds something new to its pathway.
8. **Batch** two competitors per pathway at a time; update the tracker `Competitor Matrix` once per batch.

Planning estimate (`Estimate`, not a commitment): roughly half the pilot's effort per competitor.

---

## Recommendation
Apply v1.1 to the remaining competitors in pathway batches. Test the two new pathways first with one prize platform
(Omaze, Pathway B) and one charity raffle (St. Jude Dream Home, Pathway C), after the HEARTH lead answers the
authorization questions Q-19 and Q-20.

## Evidence
Pilot outputs in `03_Competitor_Analysis/Lofty/`; sources SRC-002 … SRC-024 in the tracker Source Log.

## Risks
- Public pages change without notice; snapshots age quickly (fees, yields, terms).
- Property-level documents vary; small samples may not represent the platform.
- Pathways B and C are untested; their must-capture lists may need adjustment after the first prize and raffle profiles.
- Research-tool authorization (Q-19) and service identity rules (Q-20) are unresolved; work that depends on them should wait.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Does HEARTH accept the added `Claim type` column and the 20-dimension framework? | HEARTH lead | Review at kickoff / check-in #1 | 2026-11-18 (assumed) |
| May the researcher read documents shared via public links on competitor pages (e.g., Dropbox)? | HEARTH lead (Q-18) | Confirm research permissions | Kickoff |
| Is manual screenshot capture required for every competitor, or links sufficient? | HEARTH lead | Confirm deliverable format | Check-in #1 |
| Which research tools are approved for public-source research (AI page readers, scripted single-page fetch, public APIs such as blockchain indexers), including on sites whose terms restrict automated access? | HEARTH lead (Q-19) | Decide before next batch | Before C-04/C-06 |
| What identity, if any, may be declared to services that require one for automated access (e.g., SEC EDGAR)? | HEARTH lead (Q-20) | Decide; until then use manual browsing for such services | Before next SEC lookup |
