# Research Plan — C-02 RealT (Batch 2)

| Field | Value |
|---|---|
| Competitor ID | C-02 |
| Organization | RealT (operating legal entities to be identified — step 1) |
| Comparison group | Tokenization / investment (memo example, SRC-001 p.2) |
| Pathway | **A — Fractional real-estate investment** (methodology v1.2 §10.2) |
| Direct comparator | **C-01 Lofty** (`../Lofty/evidence_log.md`) — research targets *differences*, not a second Lofty profile |
| Owner | Adrianne (Research analyst) |
| Plan date | 2026-11-17 |
| Status | **Executed 2026-11-17** (Q-19 confirmed) — results in `evidence_log.md`, `executive_summary.md`, `../comparison_C01_C02.md`; realt.co refused automated access (403), so RealT-authored documents remain a manual-review gap. Original status: **Plan only. No RealT source has been accessed.** Retrieval blocked until Q-19 is decided, or until the researcher chooses manual browser reading (`00_Project_Management/data_handling_log.md`). SEC EDGAR automated requests excluded (Q-20) |
| Claim IDs | `E-C02-###`; scope code per sampled offering (`RLT-<property>`) |

> No facts about RealT are asserted here. *Prior-knowledge hypotheses* come from general background, are unverified,
> and exist only to direct the search; they must be confirmed from primary sources or discarded. They are never cited.

*Prior-knowledge hypotheses (unverified):* RealT offers tokens representing interests in U.S. rental properties, each
held through its own entity; tokens on one or more public blockchains; rent distributed in a digital dollar asset;
offerings described as made under U.S. private-placement and non-U.S. offering exemptions; properties concentrated in a
small number of U.S. cities; possible public records of municipal or court proceedings involving properties. → To test.

---

## 1. Research questions (priority order from the Batch 2 brief; Pathway A items in brackets)

| # | Priority area | Question — framed as a difference from Lofty | Pathway A |
|---|---|---|---|
| 1 | Operating model | Is RealT the issuer, sponsor, manager or marketplace? Which entity does what? Lofty's platform disclaims management authority [E-C01-021] — does RealT? | A2, A10 |
| 2 | Target customers | Who may invest (U.S. / non-U.S., accredited only?) and how is that stated? Lofty accepts U.S. and international investors [E-C01-007] | A8 |
| 3 | Ownership structure | Layers for ≥2 offerings: title holder, issuing entity, what the token represents, investor rights. Is the token *the* interest or a record of it (cf. Lofty CF-20)? | A1 |
| 4 | Offering basis | Exemption(s) **as stated by RealT** and any matching public filing (manual EDGAR reading only) — recorded, never interpreted | A3 |
| 5 | Revenue mechanisms | Binding fee schedule: issuance mark-up, management fees, trading fees, other. Lofty: 2.5%/3% investor, 3% seller [E-C01-029/031] | A4 |
| 6 | Money flows & custody | Payment rails; settlement asset; who holds funds; wallet custody (self-custody vs. platform). Lofty custody conflict CF-03 | A5 |
| 7 | Distributions | Currency, frequency, mechanics, who triggers them; Lofty: daily rent claims [E-C01-042] | A6 |
| 8 | Property sourcing | Does RealT buy properties itself (acquire-then-tokenize) or list third-party sellers (Lofty seller model [E-C01-046])? | A10 |
| 9 | Financial exposure | Who funds acquisition before tokens sell; what happens to unsold tokens; debt and creditor priority | A9, §6.5 |
| 10 | Customer journey | Sign-up, KYC, purchase, wallet, payouts, exit (public pages only) | A7, A8 |
| 11 | Liquidity / exit | Secondary trading venues, buy-back programmes, transfer restrictions | A7 |
| 12 | Property management & related parties | Who manages properties; related-party roles; disclosure | A10 |
| 13 | Failure scenarios | Vacancy, repairs, municipal enforcement, manager failure, platform failure, chain/stable-asset failure — who bears loss **per a cited document** | A11, §6.5 |
| 14 | Regulatory dependencies | Regulator, court or municipal records naming RealT or its entities — **described only** (§7.2) | §6.3 |
| 15 | Lessons for HEARTH | Mapped to OM-04; what RealT adds beyond Lofty | — |

## 2. Must-capture evidence (stop rule)

| ID | Item | Minimum evidence |
|---|---|---|
| RLT-M1 | Operator / issuer entities, state, governing law | Terms; offering docs (T2) |
| RLT-M2 | Ownership layers for 2 contrasting offerings | Offering document / operating agreement (T2); token contract page via **manual** block-explorer reading (T1) |
| RLT-M3 | Stated offering basis + any public filing | Offering docs (T2); EDGAR manual reading (T1) |
| RLT-M4 | Fee schedule (binding if exists) | Terms / offering docs (T2) |
| RLT-M5 | Funds path, custody, settlement asset | Terms; privacy policy (T2) |
| RLT-M6 | Distribution mechanics | Help / offering docs (T3/T2) |
| RLT-M7 | Exit and transfer restrictions | Terms / OA (T2) |
| RLT-M8 | Investor eligibility | Terms / help (T2/T3) |
| RLT-M9 | Debt and creditor priority | Offering docs (T2) |
| RLT-M10 | Related parties and manager | Offering docs; property pages (T2/T3) |
| RLT-M11 | Continuity if platform fails | Terms; offering docs (T2) |
| RLT-M12 | Public records (regulator, court, municipal) | Official sites only (T1); press only as leads (T5) |

Target: 30–45 claims (guideline). Stop when every item is evidenced or a ranked gap.

## 3. Direct comparison frame — RealT vs. Lofty (to fill after research)

Lofty column = existing verified evidence. RealT column stays `Unresearched` until sourced.

| Dimension | Lofty (C-01) — existing evidence | RealT (C-02) | Why the difference matters to HEARTH |
|---|---|---|---|
| Entity per property | Per-property LLC; Wyoming DAO LLC for one property [E-C01-013, E-C01-017] | Unresearched | Entity choice drives title, lender and recording questions (R-016) |
| What the investor holds | LLC membership; token = membership record; "direct ownership" framing conflicts with OA (CF-20) | Unresearched | Defines the customer obligation (Q-11) |
| Investor eligibility | U.S. + international, sanctioned excluded; KYC above $200 [E-C01-007/008] | Unresearched | Eligibility drives SAM and KYC cost (V-061) |
| Property sourcing | Third-party sellers keep ≥10% [E-C01-046]; whether Lofty acquires properties not established | Unresearched | Acquire-then-sell implies inventory exposure (V-110) |
| Fees | 2.5% buy / 3% sell; seller 3% [E-C01-029/031] | Unresearched | Revenue benchmarks (V-032) |
| Settlement and custody | USDL settlement; "non-custodial" vs. cash balances (CF-03) [E-C01-037, E-C01-041] | Unresearched | Custody questions (R-017) |
| Distributions | Daily rent claims [E-C01-042] | Unresearched | Payout operations (F-037) |
| Liquidity | In-platform exchange framing vs. terms (CF-04) | Unresearched | Secondary market is deferred for HEARTH (F-050) |
| Manager / related parties | Related-party manager; deferred fees on one property [E-C01-047] | Unresearched | Governance risk (R-019) |
| Public records | 2022 DFPI consent order — findings neither admitted nor denied [E-C01-062/063] | Unresearched | Regulatory history as trust barrier (H-016) |
| Chain dependence | Algorand assets [E-C01-016] | Unresearched | Token layer conditional for HEARTH (F-051) |

## 4. Source selection

| Priority | Source | Tier |
|---|---|---|
| 1 | Terms of service, privacy policy, risk disclosures | T2 |
| 2 | Offering documents / operating agreements for 2 contrasting properties (openly linked only) | T2 |
| 3 | Help / FAQ / how-it-works | T3 |
| 4 | 2 property pages (different city or structure) | T3 |
| 5 | Token contract pages — **manual** block-explorer reading (public APIs suspended) | T1 |
| 6 | SEC EDGAR — **manual browser reading only** (Q-20) | T1 |
| 7 | State business registries for issuing entities | T1 |
| 8 | Regulator, court or municipal records — official sites only | T1 |
| 9 | Independent press | T5, leads only |

Excluded: account creation, purchases, wallet connection, contact with RealT, property managers, tenants or investors.
Private individuals by role only.

## 5. Pre-retrieval checklist (§6.9) — not started

| Site (identity to confirm) | Tool authorized (Q-19) | Terms checked | robots.txt | Identity request? | Status |
|---|---|---|---|---|---|
| RealT website(s) | **Pending** | — | — | — | Not started |
| Block explorer(s) | **Pending** (public APIs suspended) | — | — | — | Not started |
| SEC EDGAR | Manual only | — | — | **Yes — Q-20** | Automated excluded |
| State registries / regulators / courts | **Pending** | — | — | Check | Not started |

## 6. Deliverables (after authorization)
`RealT/evidence_log.md` · `executive_summary.md` · compact `company_profile.md` · §3 comparison completed as
`../comparison_C01_C02.md` · tracker (Source Log from next free SRC-ID; Competitor Matrix C-02).

## Recommendation
Start with the identity check and two contrasting offering documents; they answer the ownership and sourcing
differences that matter most for HEARTH (who holds inventory before interests sell).

## Evidence
Methodology v1.2 §§6, 10.2, 11; Lofty evidence log (claim IDs above). No RealT sources consulted.

## Risks
- RealT may use several entities and chains; mis-attribution risk (§6.3).
- Public records about properties may involve private individuals (tenants, residents) — record by role only.
- Offering documents may sit behind login; record as gaps, never bypass.

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Which tools are authorized (Q-19)? | HEARTH lead | Decide | Before retrieval |
| May EDGAR be read, and is manual browser reading acceptable meanwhile (Q-20)? | HEARTH lead | Decide | Before SEC lookups |
