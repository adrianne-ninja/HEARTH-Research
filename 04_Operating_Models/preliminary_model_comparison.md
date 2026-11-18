# Preliminary Operating-Model Comparison (Workstream C)

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Date | 2026-11-16 (Week 1; preliminary) |
| Inputs | Assignment memo SRC-001 (pp.1–7); competitor evidence: Lofty C-01, Omaze C-04 (Great Britain 2026), St. Jude Dream Home C-06. **Updated 2026-11-17** with Batches 2–4 (RealT C-02, Propy C-03, HGTV C-05, Arrived C-09, Rafflebox C-10; case studies C-07/C-08) — see §7–§8 |
| Status | **Research comparison only. No model is approved or preferred; no feasibility scores; no legal conclusions** (SRC-001 p.2, p.6; tracker A-001, A-012) |
| Companion files | `candidate_paths_outline.md` · `money_flows.md` · `../06_Financial_Analysis/pilot_variables.md` |

**Basis tags (every cell):**
**[M]** Verified from memo (SRC-001) · **[C]** Verified competitor finding — what a competitor's documents *say* (claim ID; not proof it works or is lawful) ·
**[H]** HEARTH hypothesis · **[A]** Assumption · **[U]** Unknown / open question.

> Model names come from the memo; the document that defines the "Model 12 / 04 / 13" numbering has not been received
> (A-005, Q-07). The memo warns not to assume paid entries, security issuance or transaction fees are available in
> every model (SRC-001 p.3; A-008). **No skill-competition comparable has been researched yet** — Model 13 rests on
> memo text and hypotheses only.

---

## 1. Model 12 — Commercial free-entry sweepstakes (OM-01)
*Closest researched analogue: Omaze UK (Great Britain, 2026) — a commercial prize draw with a free postal route.*

| # | Dimension | Content | Basis |
|---|---|---|---|
| 1 | Customer & value proposition | Consumers attracted by a chance to win a home for a small or no payment | [H]; Omaze analogue [C E-C04-009/010] |
| 2 | What the customer receives | An entry (chance) only; the winner receives the property — title or other transfer form to be confirmed | [H]; Omaze: entries + direct title transfer to winner [C E-C04-026] |
| 3 | Operator & entities | HEARTH as sponsor/promoter; property owner or seller; payment processor; independent draw administrator; title/escrow provider; possibly a charity partner; regulators per jurisdiction | [H]; parties list [M p.2]; Omaze uses an independent scrutineer and a charity partner [C E-C04-014/018] |
| 4 | Property sourcing & ownership | Options: HEARTH buys; owner/developer commits property under contract; sponsor contributes. **Who holds title before the award** is a gating issue | [M "secured property/prize"]; [H]; Omaze's pre-transfer holder undisclosed [C G-01] |
| 5 | Potential revenue sources | Paid entries **only if permitted**; sponsor income; other permitted fees | [M p.3]; Omaze retains entry revenue (amounts undisclosed) [C E-C04 G-02] |
| 6 | Money flow | See `money_flows.md` §1 | [H] |
| 7 | Major cost categories | Property acquisition/commitment; promotion; identity verification; payment processing; legal/compliance; insurance; operations; development; support **[M p.3]** + draw administration, free-entry processing, transfer taxes and conveyancing, any winner cost package, any charity commitment | [M]; winner-cost package and charity guarantee observed at Omaze [C E-C04-017/028/029] |
| 8 | Funding & capital | Prize likely must be secured before launch → capital or binding commitment before revenue | [M gating issue]; amount [U] |
| 9 | Demand risk | If the prize is guaranteed, the promoter absorbs any shortfall; conditional prizes/thresholds are a counsel question | [H]; Omaze rules *commit* to a guaranteed winner and £1m charity amount while reserving alteration rights — exposure not demonstrated [C CF-01] |
| 10 | Failure scenarios & refunds | Low entries; cancellation; winner ineligible/declines; title defect; processor withdrawal; promoter insolvency. Refund policy for HEARTH unknown | [H]; Omaze: no refunds after close (single read) [C E-C04-037] |
| 11 | Regulatory dependencies | Lottery/sweepstakes, gambling, consumer protection, advertising, privacy, tax, title, payments per jurisdiction → R-002, R-006, R-007, R-008, R-020, R-022, R-023, R-026 | [M p.2]; questions only |
| 12 | Operational complexity drivers | Property acquisition and holding; jurisdiction-specific rules; free-entry intake; draw administration; winner verification; transfer and tax handling | [H] |
| 13 | Technology requirements | Entry and payment flow; free-entry intake; eligibility/geo checks; draw via third-party administrator or audited engine; admin/audit console; communications. No blockchain need identified | [M p.4 modules]; [H] |
| 14 | Minimum viable pilot | One property, one jurisdiction, third-party draw administrator, mostly manual operations — **only if counsel confirms a structure** | [H]; Q-14 |
| 15 | Critical gaps & management decisions | Launch geography (Q-02); who funds/holds the prize (Q-12); guarantee policy and funding-exposure limit (Q-21); charity component yes/no; counsel engagement (Q-08) | [U] |

## 2. Model 04 — Charity-led raffle (OM-02)
*Closest researched analogue: St. Jude Dream Home Giveaway (three U.S. campaigns).*

| # | Dimension | Content | Basis |
|---|---|---|---|
| 1 | Customer & value proposition | Ticket buyers who want to support a charity and win a home | [H]; St. Jude analogue [C E-C06-008] |
| 2 | What the customer receives | A raffle ticket (chance); the winner receives the property | [H]; St. Jude: $100 ticket, televised award [C E-C06-008/018] |
| 3 | Operator & entities | A nonprofit conducts the raffle; HEARTH's role (service provider, property sourcer, technology) and whether it may be paid are **unknown**; builders/sponsors; payment processor; title provider; state regulators | St. Jude: "conducted by and benefits ALSAC/St. Jude" [C E-C06-001]; HEARTH role [U] (R-025) |
| 4 | Property sourcing & ownership | Donated, sponsored or purchased property; pre-draw ownership is a gating issue | [M]; St. Jude documents builder-donated time/materials; land and pre-draw ownership undisclosed [C E-C06-004–006; G-01] |
| 5 | Potential revenue sources | For the charity: ticket proceeds. For HEARTH: service/platform fees or sponsor income **only if permitted** | [M p.3]; St. Jude: "all of the proceeds go directly to St. Jude" [C E-C06-019]; HEARTH fees [U] |
| 6 | Money flow | See `money_flows.md` §2 | [H] |
| 7 | Major cost categories | Memo categories + licences/permits, charity administration, campaign marketing, draw and announcement | [M]; [H] |
| 8 | Funding & capital | Depends on who supplies the property and who carries campaign costs (charity, HEARTH, sponsors) | [U]; in-kind contributions documented at St. Jude, share of total cost unknown [C] |
| 9 | Demand risk | Allocation between charity, HEARTH and sponsors is contractual and **unknown**; evidence does **not** show donors bear shortfalls | [U]; St. Jude shortfall handling undocumented [C G-02] |
| 10 | Failure scenarios & refunds | Under-sale; licence refused/withdrawn; charity partner exits; house not completed; title problems; refunds unknown | [H]; St. Jude refunds = gap [C G-03] |
| 11 | Regulatory dependencies | Who may conduct a raffle, licence per state, online-sale and channel limits, charity solicitation registration, tax treatment of tickets and prizes → R-021, R-022, R-023, R-025, R-026 | [M]; St. Jude shows a state authority line per market and no online reservations in California [C E-C06-010/020–023] |
| 12 | Operational complexity drivers | Three-party structure (charity, HEARTH, property supplier); per-state licences; channel restrictions; charity reporting | [H] |
| 13 | Technology requirements | Ticket reservation/sale by state rules; payment collection; draw/announcement; reporting to charity and regulators | [M p.4]; [H] |
| 14 | Minimum viable pilot | One licensed nonprofit partner, one local raffle in one state where permitted, HEARTH in a defined service role | [H]; subject to R-021/R-025 |
| 15 | Critical gaps & management decisions | Charity partner; HEARTH compensation model; state selection; who carries shortfall; counsel engagement | [U] |

## 3. Model 13 — Genuine skill competition (OM-03)
*No comparable researched yet (candidate for T-009 shortlist).*

| # | Dimension | Content | Basis |
|---|---|---|---|
| 1 | Customer & value proposition | Participants who compete on a defined skill for the chance to win a property; **format undefined** | [M model name]; [H] |
| 2 | What the customer receives | Participation and judged result; the winner receives the property | [H] |
| 3 | Operator & entities | HEARTH as organizer; independent judges/judging organization; property owner; payment processor (if fees); title provider; regulators | [H] |
| 4 | Property sourcing & ownership | As Model 12; pre-award ownership is a gating issue | [M]; [H] |
| 5 | Potential revenue sources | Entry fees **only if permitted** for skill contests in target jurisdictions; sponsor income | [M p.3]; [U] |
| 6 | Money flow | See `money_flows.md` §3 | [H] |
| 7 | Major cost categories | Memo categories + judging panel, scoring/appeals process, content moderation | [M]; [H] |
| 8 | Funding & capital | Prize commitment before revenue, as Model 12 | [H]; amount [U] |
| 9 | Demand risk | As Model 12 if the prize is guaranteed; participation may be lower if skill effort is high | [H] |
| 10 | Failure scenarios & refunds | Too few qualified entries; judging disputes or challenges; tie-breaks; winner ineligible; title problems | [H] |
| 11 | Regulatory dependencies | What makes a contest skill-based rather than chance in each jurisdiction; entry-fee rules; consumer protection; tax → R-024, R-008, R-022, R-026 | [M]; questions only |
| 12 | Operational complexity drivers | Designing defensible judging criteria; independent judges; audit trail; appeals | [H] |
| 13 | Technology requirements | Submission intake, judging workflow and scoring, audit log, communications | [M p.4 "Draw/skill validation"]; [H] |
| 14 | Minimum viable pilot | One competition, one jurisdiction, published criteria, independent judges, manual scoring | [H]; subject to R-024 |
| 15 | Critical gaps & management decisions | What skill; whether HEARTH wants this path at all; comparable research (T-009); counsel view on skill vs. chance | [U] |

## 4. Fractional / tokenized real-estate investment (OM-04)
*Closest researched analogue: Lofty (U.S.; per-property LLCs; tokens on Algorand).*

| # | Dimension | Content | Basis |
|---|---|---|---|
| 1 | Customer & value proposition | Investors seeking small-ticket property exposure and income; property owners seeking liquidity without new debt | [H]; Lofty analogue [C E-C01-007/046] |
| 2 | What the customer receives | An ownership or economic interest; layers (title, entity interest, economic right, optional token) must be defined by counsel | [U]; Lofty: LLC membership + economic share + token [C E-C01-013–019] |
| 3 | Operator & entities | HEARTH platform; per-property entity; property manager; identity-verification and payment vendors; any licensed intermediaries counsel requires; custodian/transfer agent if needed | [H]; Lofty vendors and roles [C E-C01-010/021/025] |
| 4 | Property sourcing & ownership | Owners list equity (Lofty pattern) or HEARTH acquires; entity holds title | [H]; Lofty seller program [C E-C01-015/046]; whether Lofty acquires properties not established |
| 5 | Potential revenue sources | Transaction, listing, servicing or management fees **only if permitted** | [M p.3]; Lofty fees 2.5%/3% investor, 3% seller [C E-C01-029/031] |
| 6 | Money flow | See `money_flows.md` §4 | [H] |
| 7 | Major cost categories | Memo categories + entity formation, offering/legal documentation, investor KYC/AML, custody, property management, distributions, investor tax reporting | [M]; Lofty offering-level costs [C E-C01-035] |
| 8 | Funding & capital | Platform build and legal before launch; property capital from investors and/or sellers; any HEARTH inventory or regulatory capital unknown | [H]; [U] |
| 9 | Demand risk | Unsold interests remain with the seller or HEARTH, depending on structure; investors bear value/income risk | [H]; Lofty: unsold shares remain with seller (*Inferred*); disclaimers of partial or total loss [C E-C01-074] |
| 10 | Failure scenarios & refunds | Payout pauses; related-party manager conflicts; platform failure continuity; token/legal record mismatch; regulatory action | Lofty examples [C E-C01-047, CF-11, G-15; E-C01-062–063 (DFPI findings neither admitted nor denied)] |
| 11 | Regulatory dependencies | Securities, custody/money transmission, KYC/AML, disclosures, related parties, title/lender acceptance → R-003, R-013, R-015–R-019, R-026 | [M p.2]; questions only |
| 12 | Operational complexity drivers | Ongoing investor relationship: onboarding, distributions, governance, reporting, tax forms, secondary transfers | [H]; Lofty features [C] |
| 13 | Technology requirements | Investor onboarding/KYC, ownership register (conventional or token — **conditional**), distributions, reporting; secondary marketplace deferred | [M p.3 F, p.4 "Defer pending model validation"]; [H] |
| 14 | Minimum viable pilot | One property, conventional records, limited investor group, manual distributions — only within a structure counsel confirms | [H]; Q-14 |
| 15 | Critical gaps & management decisions | Existing HEARTH RWA assets (A-004, Q-03); investor type; jurisdiction; appetite for securities-type obligations | [U] |

---

## 5. Cross-model differences (what changes the business)

| Topic | Model 12 sweepstakes | Model 04 charity raffle | Model 13 skill | Fractional investment |
|---|---|---|---|---|
| Customer relationship | One-off chance | One-off chance + charitable motive | One-off competition | Ongoing ownership/income |
| HEARTH revenue (if permitted) | Entries [U]; sponsors | Service fees to/through charity [U] | Entry fees [U]; sponsors | Transaction/servicing fees [U] |
| Who holds the property pre-award | Gate [U] | Gate [U] | Gate [U] | Per-property entity [H] |
| Upfront capital before revenue | Property/prize commitment [H] | Depends on donor/charity arrangement [U] | Property/prize commitment [H] | Platform + legal; property capital from investors/sellers [H] |
| Who carries a demand shortfall | Promoter if guaranteed [H] | Contractual — unknown [U] | Promoter if guaranteed [H] | Seller/HEARTH (unsold interests); investors (value) [H] |
| Primary counsel workstream | Sweepstakes/lottery & free entry | Raffle licensing & charity rules | Skill vs. chance | Securities & custody |
| Competitor evidence | Omaze UK (one unit) | St. Jude (3 campaigns) | **None yet** | Lofty |

## 6. Management decisions needed (HEARTH, not the researcher — SRC-001 p.6)
1. Which paths to research deeper at the Day-10 checkpoint (Q-01, Q-13).
2. Launch geography for participants and properties (Q-02).
3. Maximum capital HEARTH would commit to a property/prize before revenue (Q-21).
4. Willingness to guarantee prizes regardless of demand, and to partner with a nonprofit.
5. Whether a non-blockchain pilot is acceptable (Q-14).
6. Counsel engagement and timing (Q-08).

## 7. Evidence update after 8 organizations + 2 case studies (2026-11-17)

Tags as above. **[C]** now also covers press-reported findings (labeled `Secondary source` in the logs). Sections 1–4
remain valid. This adds what changed.

| Path | New evidence | Effect on the comparison (conditional) |
|---|---|---|
| **Model 12** | **HGTV (U.S.):** free entry, sponsor and media-funded; winner may take $750k cash instead of the house (rules transcription); press says most past winners take cash [C E-C05-003/010/019]. Omaze unchanged | Model 12 splits into **(a) paid entry + free route** and **(b) free entry, sponsor-funded** [H]. Variant (b) removes entry-demand risk but depends on sponsor value HEARTH cannot yet show (H-004). A cash alternative is a likely design consideration (R-028) |
| **Model 04** | **Rafflebox (Canada):** charity holds the licence and receives ticket money in its own account; platform earns subscription + raffle fees [C E-C10-003/005/008]. St. Jude unchanged | Evidences a **service-provider role** for a commercial company alongside licensed charities [C]. Whether HEARTH could take that role and be paid is still R-025, plus supplier registration (R-031) |
| **Model 13** | **Two owner-run essay contests:** one completed (Maine 2015), one failed and refunded (Alberta 2019); regulator guidance says most fail for lack of entrants [C E-C07-010, E-C08-006/013] | Evidence base remains **weak**: no organization-run comparable. Thresholds, fee holding and refunds become core design questions (R-029). Skill status remains a counsel question (R-024) |
| **Fractional investment** | **Arrived:** Reg A series LLCs, no blockchain found, Washington consent order on notice filings [C E-C09-004/006/009/021]. **RealT:** press reports tokens sold before deeds transferred; payouts stopped after enforcement [C E-C02-009/011/026] | A conventional-records route is evidenced at one operator [C]; whether tokens add value for HEARTH is untested [H]. **Funds-to-title sequencing** (R-027) and state filings (R-032) join securities and custody as gating questions |
| **All paths** | **Propy:** licensed title/escrow with closing software and an on-chain record alongside county recording [C E-C03-006/013] | A buy option for title and escrow functions (WS-F); the legal effect of any on-chain record is a counsel question (R-030) |

## 8. Operating-role alternatives across the four paths (strategic comparison — not new models)

The same candidate path can be run with HEARTH in different **roles**. These are research alternatives for the Day-10
discussion, **not approved models**. All cells are hypotheses [H] unless they cite a competitor pattern [C].

| Dimension | **A. HEARTH as business / campaign operator** | **B. HEARTH as technology and service platform** | **C. Hybrid** |
|---|---|---|---|
| Description | HEARTH is promoter, offeror or organizer and contracts the property | HEARTH supplies software, payments integration, compliance workflow and title handoff to a licensed or permitted party (charity, host, sponsor, issuer) that runs the campaign or offering | Platform role by default; HEARTH runs selected flagship campaigns itself, or offers property sourcing as an extra service |
| Competitor patterns | Omaze, HGTV (prize); Arrived, RealT (investment) [C] | Rafflebox (charity raffle) [C]; Propy (title/escrow); Raffall-type host platforms (not counted) | Lofty (platform with seller-listed properties) [C]; no clear prize-side example researched |
| Revenue mechanisms | Paid entries or investor fees **only if permitted**; sponsor income; possibly a property margin | Subscription, per-campaign or per-transaction service fees; property sourcing fees **only if permitted** (R-025) | Both, by line of business |
| Upfront capital | High: property/prize commitment or acquisition before revenue (V-001, V-110) | Lower: platform build, compliance, any supplier registration (V-080, V-081, V-091) | Medium: platform + capital for selected campaigns |
| Financial exposure | Demand shortfall on a committed prize (Models 12/13); unsold interests (investment); winner costs | Counterparty and volume risk; reputational risk if a client's campaign fails; little or no property exposure | Concentrated in the campaigns HEARTH operates |
| Operational responsibilities | Property sourcing, holding, rules, draw/judging, winner transfer, investor operations | Platform reliability, payments integration, audit logs, client onboarding and due diligence | Both, with internal separation |
| Regulatory dependencies | HEARTH is the regulated party: R-002, R-020, R-021, R-024, R-015, R-027, R-032 | The **client** is the licensee or issuer; HEARTH's own status as supplier or intermediary is the question: R-025, R-031, R-007, R-011, R-030 | Both sets |
| Customer (who pays HEARTH) | Consumers or investors | Charities, hosts, sponsors, issuers (B2B) | Both |
| MVP implications | Consumer-facing journeys (entry/investment, payments, winner or investor handling) plus property intake (F-004, F-020–F-040) | Client admin console, configurable rules, payments into **client-owned accounts**, certified draw or integration, reporting (F-008/F-009, F-012, F-026, F-033) | Platform core first; operator features only for flagship campaigns |
| Customer evidence needed | H-002, H-003, H-013, H-017 | H-006 (charities), H-004 (sponsors), H-001 (owners as hosts); client willingness to pay fees (no variable yet) | Both |
| Main open questions | Q-21 funding limit; Q-02 geography | R-025/R-031 for the target jurisdiction; pricing evidence (Rafflebox fees unpublished) | Which flagship campaigns justify capital |

**Applicability by path (hypotheses):**

| Path | Operator role | Platform role | Hybrid |
|---|---|---|---|
| Model 12 | Omaze/HGTV pattern | Host-platform pattern (Raffall-type, evidence weak) | Platform + occasional flagship draw |
| Model 04 | Charity must conduct, so HEARTH cannot be the operator in the St. Jude sense [C E-C06-001]; HEARTH's role is at most a contracted service | **Most directly evidenced** (Rafflebox) | Sourcing + platform services for charities |
| Model 13 | Owner/organizer pattern (C-07/C-08) | Contest-hosting platform for property owners (no comparable) | — |
| Investment | Arrived/RealT pattern (acquire-then-sell) | Seller-listing platform (Lofty-type); licensed intermediaries may be required (R-015) | Seller listings + selected acquisitions |

Conditional observations:
- **Lower capital.** The platform role would reduce HEARTH's pre-revenue capital. It would also cap revenue at fees,
  and depends on counsel confirming that HEARTH may be paid as a supplier or intermediary.
- **Clearest evidence.** Model 04 offers the most clearly evidenced platform role. Model 13 has none.
- **Sponsor value.** Any role is weaker without sponsor or client evidence (H-004, H-006).

**Not established.** No source shows that any of these roles is commercially viable for HEARTH.

## Recommendation
- **Day 10:** carry all four paths into Week 2 as research directions. Ask leadership which **operating role**
  (operator, platform or hybrid) to research for each path; this is a management decision (new Q-25).
- **Counsel first:** prioritize the counsel questions that could rule out a path or a role early:
  - R-020, R-021, R-024 and R-015 (path workability);
  - R-025 and R-031 (whether HEARTH may be paid as a supplier, and supplier registration);
  - R-027 (funds raised before title).
- **Funding exposure:** keep the funding-exposure decision (Q-21) on the critical path.

## Evidence
SRC-001; competitor evidence logs C-01, C-04, C-06 (claim IDs cited in cells).

## Risks
- Competitor patterns are from single units/samples and may not transfer to HEARTH's jurisdictions.
- Model 13 has no competitor evidence; Model 04's HEARTH role is entirely unknown.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| What do "Model 12 / 04 / 13" refer to in HEARTH's source documents? | HEARTH lead | Q-07 | Kickoff |
| R-020 – R-026 | Counsel | Include in Week 2 first-pass legal questions | Week 2 |
| Q-21 funding-exposure limit | HEARTH founders | Ask at kickoff | Before WS-D model |
