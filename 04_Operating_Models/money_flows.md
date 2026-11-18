# Preliminary Money-Flow Diagrams — Candidate Operating Models

| Field | Value |
|---|---|
| Date | 2026-11-16 (preliminary) |
| Status | **All HEARTH flows are hypothetical.** No structure, partner, fee or flow has been confirmed or approved. Diagrams are for research and counsel discussion only; they are not legal structures |
| Notation | Every arrow is dashed and prefixed `H:` = **hypothetical** transfer or relationship. Where a similar *pattern* was documented at a researched competitor, it is cited in the table under the diagram — this does not make it a HEARTH fact |
| Editable source | Mermaid blocks below |

Parties used across models: participants/investors · HEARTH · property owner/seller · nonprofit · sponsors · payment
processor · escrow/title provider · draw administrator or judges · identity-verification vendor · winner/investor ·
tax authority · regulators · counsel.

---

## 1. Model 12 — Commercial free-entry sweepstakes

```mermaid
flowchart LR
  P[Participants - paid entry] -. "H: entry payments (if permitted)" .-> PP[Payment processor]
  F[Participants - free entry] -. "H: free entries (no money)" .-> DA[Independent draw administrator]
  PP -. "H: net settlement" .-> HE[HEARTH - sponsor/promoter]
  SP[Sponsors] -. "H: sponsorship fees" .-> HE
  HE -. "H: purchase price or commitment fee" .-> OW[Property owner/seller]
  OW -. "H: title held pending award (holder TBD)" .-> ES[Escrow / title provider]
  HE -. "H: optional charity commitment" .-> NP[Nonprofit partner]
  HE -. "H: entries list" .-> DA
  DA -. "H: winner selection" .-> W[Winner]
  ES -. "H: title transfer" .-> W
  HE -. "H: transfer taxes, closing costs, any winner cost package" .-> ES
  W -. "H: income/transfer taxes (allocation TBD)" .-> TX[Tax authorities]
  HE -. "H: refunds if draw cancelled (policy TBD)" .-> P
```

| Element | Documented competitor pattern (not a HEARTH fact) |
|---|---|
| Free entry treated like paid entry; independent scrutineer | Omaze UK [E-C04-012, E-C04-014] |
| Guaranteed charity amount from operator | Omaze UK £1m per draw [E-C04-017] |
| Operator pays stamp duty, conveyancing, running-cost cash | Omaze UK [E-C04-028, E-C04-029] |
| Pre-award property holder | **Unknown** even at Omaze [G-01] |

## 2. Model 04 — Charity-led raffle

```mermaid
flowchart LR
  B[Ticket buyers] -. "H: ticket payments (channels per state)" .-> PP[Payment processor]
  PP -. "H: proceeds" .-> NP[Nonprofit - conducts raffle]
  BL[Builder / property owner] -. "H: donated or sold property" .-> ES[Escrow / title provider]
  SP[Sponsors] -. "H: in-kind products, extra prizes, cash" .-> NP
  NP -. "H: service fee (only if permitted)" .-> HE[HEARTH - service provider?]
  HE -. "H: property sourcing, marketing, technology services" .-> NP
  NP -. "H: draw and award" .-> W[Winner]
  ES -. "H: title transfer" .-> W
  W -. "H: taxes before delivery?" .-> TX[Tax authorities]
  RG[State regulator] -. "H: licence / permit" .-> NP
  NP -. "H: refunds (policy unknown)" .-> B
```

| Element | Documented competitor pattern (not a HEARTH fact) |
|---|---|
| Nonprofit conducts and benefits | St. Jude [E-C06-001] |
| Builders donate time and materials; sponsors donate products | St. Jude [E-C06-003–007] — land and cash costs undisclosed |
| Winner pays home taxes before delivery | St. Jude [E-C06-015] |
| State authority line per market; no online reservations in California | St. Jude [E-C06-010, E-C06-020–023] |
| Paid role for a commercial company | **Not observed** — R-025 |

## 3. Model 13 — Genuine skill competition

```mermaid
flowchart LR
  C[Competitors] -. "H: entry fees (only if permitted)" .-> PP[Payment processor]
  PP -. "H: net settlement" .-> HE[HEARTH - organizer]
  SP[Sponsors] -. "H: sponsorship" .-> HE
  HE -. "H: judging fees" .-> J[Independent judges]
  C -. "H: submissions" .-> J
  J -. "H: scored result" .-> W[Winner]
  HE -. "H: purchase price or commitment" .-> OW[Property owner/seller]
  OW -. "H: title pending award" .-> ES[Escrow / title provider]
  ES -. "H: title transfer" .-> W
  W -. "H: taxes (allocation TBD)" .-> TX[Tax authorities]
  HE -. "H: refunds if cancelled (policy TBD)" .-> C
```

No competitor pattern researched (T-009). Every element is a hypothesis.

## 4. Fractional / tokenized real-estate investment

```mermaid
flowchart LR
  I[Investors] -. "H: subscription funds" .-> PP[Payment processor / custodian]
  PP -. "H: purchase proceeds (minus fees)" .-> OW[Property owner/seller]
  OW -. "H: title contributed to entity" .-> SPV[Per-property entity]
  SPV -. "H: ownership interests (register: conventional or token - conditional)" .-> I
  KYC[Identity-verification vendor] -. "H: verification" .-> I
  T[Tenants] -. "H: rent" .-> PM[Property manager]
  PM -. "H: net rent after expenses and fees" .-> SPV
  SPV -. "H: distributions" .-> I
  I -. "H: transaction fees (if permitted)" .-> HE[HEARTH - platform]
  OW -. "H: listing/seller fee (if permitted)" .-> HE
  L[Lender] -. "H: debt (secured, ranks before investors)" .-> SPV
  I -. "H: tax reporting" .-> TX[Tax authorities]
```

| Element | Documented competitor pattern (not a HEARTH fact) |
|---|---|
| Per-property LLC holding title; investors are members | Lofty [E-C01-013–015] |
| Investor fees 2.5% buy / 3% sell; seller fee 3% | Lofty [E-C01-029, E-C01-031] |
| Secured creditors paid before members | Lofty (one property's OA) [E-C01-023] |
| Settlement through a platform dollar token | Lofty USDL [E-C01-037] — custody position conflicted (CF-02, CF-03) |
| Property manager may be a related party | Lofty (one property) [E-C01-024–025, E-C01-047] |

---

## Recommendation
Use these diagrams to brief counsel on *where money and title would sit* in each path; the first question for every
path is who holds the property and customer funds before the award or issuance.

## Evidence
Competitor patterns cited by claim ID; memo parties list (SRC-001 p.2).

## Risks
Diagrams simplify; real structures may need more entities (e.g., separate escrow per jurisdiction).

## Open questions
Who holds title pre-award (R-022); who may hold customer funds (R-011, R-017); HEARTH's permitted role and fees (R-025, R-026).
