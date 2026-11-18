# RealT (C-02) — Executive Summary

*Tokenization/investment comparable · Pathway A · researched 2026-11-17 from public sources · no legal conclusions; no
HEARTH model implied.* Details: `evidence_log.md` (`E-C02-###`).

**Evidence limitation, up front.** RealT's own site refused automated access, so **no RealT-authored document was
read**. Everything below comes from press reporting (Michigan Public/Outlier Media, BridgeDetroit, WDET) of company
statements, a City of Detroit lawsuit and court orders. Allegations are recorded as allegations. Scope: the **Detroit
portfolio, 2023 – March 2026**.

## Business questions

| # | Question | Answer (as reported) | Strength |
|---|---|---|---|
| 1 | Operating model | Florida-based company marketing a "decentralized real estate security token platform"; buys rental properties and divides them into digital tokens [E-C02-001/002] | Press ×2 |
| 2 | Target customers | **Non-U.S. investors only** ("U.S. residents are barred"); from $50 with a crypto wallet; 65,000+ "registered investors" self-reported [E-C02-003/004/006] | Press |
| 3 | Value proposition | Rent income and voting rights per property token; marketed 2% vacancy and 10% return [E-C02-005/016] | Press quoting company |
| 4 | Ownership structure | Company says token holders "are legal owners"; lawsuit names RealT plus **165 related entities**; reporting found deeds for a 39-home bundle still in a third-party seller's name, and county records showing RealT as owner in only three cases examined [E-C02-008/010/011/014] | **Critical conflict CF-01** |
| 5 | Revenue streams | **Not evidenced** — fee schedule unread (G-03) | Gap |
| 6 | Money flows | Investors → RealT for tokens (crypto) → property purchase (sometimes after the token sale) → property managers collect rent → weekly distributions to token holders [E-C02-009/015/017] | Press |
| 7 | Property sourcing & financial exposure | RealT signs a purchase agreement, **then** sells tokens to fund it; one bundle (>$2.72m raised) had not closed over a year later; company said 80% was paid and the final payment was due by May 2026 [E-C02-009/012/013] | Press; outcome unknown |
| 8 | What happened under stress | City nuisance lawsuit (Jul 2025, 400+ properties, alleged code, tax and blight arrears) → court order: no rent collection or evictions without compliance certificates; rent to an escrow account for repairs → Feb 2026 distributions suspended ("The model no longer works") → partial portfolio sales proposed → tokens trading far below issue value [E-C02-019–030] | Press ×2 |
| 9 | Property management | Third-party managers per property, later an in-house manager; RealT blamed former managers for misusing funds; the in-house manager reportedly stopped day-to-day maintenance [E-C02-017/018/028] | Press |
| 10 | Regulatory dependencies | Municipal rental compliance (certificates of compliance), property tax, transfer affidavits, state affordable-housing compliance, plus securities offering rules (basis unread, G-04) [E-C02-020/031/032] | Press; legal meaning → counsel |
| 11 | Product features | Token marketplace, small tickets, crypto payment, weekly payouts, property voting (marketing) | Press quoting company |
| 12 | After March 2026 | Search leads (unverified) mention a special fiduciary (April 2026) and a voluntary-liquidation announcement (July 2026) | **UV — gap G-07** |

## Money flow (as reported; dashed = undocumented)

```mermaid
flowchart LR
  I[Non-U.S. investors] -- "crypto payment for tokens" --> R[RealT and related entities]
  R -- "purchase agreement; payment sometimes after token sale" --> S[Seller]
  S -. "deed transfer (delayed or not recorded in reported cases)" .-> E[(Property entity)]
  T[Tenants] -- "rent" --> M[Property manager]
  M -. "net rent (manager funds misuse alleged by company)" .-> R
  R -- "weekly distributions (suspended Feb 2026)" --> I
  C[Court order Jul 2025] -- "rent to escrow, repairs only" --> X[(Escrow)]
```

## Lessons for HEARTH (hypotheses, investment path OM-04)
1. **Sequence matters more than technology.** Selling interests before title is secured put investors' money at risk
   of a failed or delayed closing. A HEARTH pilot would need an explicit rule on when customer funds may be released
   relative to title (new counsel question R-027).
2. **Operating compliance drives investor income.** Municipal code compliance, taxes and property management, not the
   token layer, determined whether distributions could continue. WS-D needs reserves and stress tests for repairs,
   arrears and enforcement (V-003, V-102).
3. **Related-entity sprawl is a trust and enforcement risk.** 165 related entities became a point of attack in
   litigation. A simpler, documented entity structure is a design consideration (R-016, R-019).
4. **Distributions must be funded from actual rent.** Payouts reportedly continued for properties not collecting rent,
   then stopped abruptly. Distribution rules and disclosures are an MVP-critical feature (F-037).
5. **Excluding U.S. investors did not remove U.S. property-level obligations.** Property jurisdiction and investor
   jurisdiction are separate gates (Q-02).

## Top conflicts and gaps
- **CF-01 Critical:** the company says token holders are legal owners, but reported deed records say otherwise.
- **G-01 Critical:** RealT's own documents are unread (access refused).
- **G-02 Critical:** what token holders receive in a wind-down.
- **G-03 High:** fees.
- **G-04 High:** offering basis.
- **G-07 Medium:** events after March 2026.
