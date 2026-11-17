# Lofty (C-01) — Customer Journey and Money Flows

| Field | Value |
|---|---|
| Competitor | C-01 Lofty AI, Inc. (lofty.ai) |
| Researched / verified | 2026-11-16 |
| Basis | Public pages only. **No account was created**; every logged-in step is the company's *description*, not an observation. |
| Evidence | Claim IDs refer to `evidence_log.md` |

**Visibility key**

| Code | Meaning |
|---|---|
| **PUB-OBS** | Publicly visible; observed directly on 2026-11-16 |
| **PUB-DESC** | Described on public pages but happens behind login — **not observed** |
| **DOC** | Stated in a binding/governing document (terms, privacy, operating agreement) |
| **UNK** | Not documented publicly |

---

## 1. Investor journey

| # | Stage | What happens (as stated) | Visibility | Claim IDs | Notes / unverified points |
|---|---|---|---|---|---|
| 1 | Discover | Home page: daily rent, "Sell anytime", ~$50 shares, metrics ($100M+ invested, 40K+ investors — self-reported), press/review quotes, "Buy $50, get $50 free" | PUB-OBS | 044, 068 | Metrics undefined (CF-13) |
| 2 | Browse | Marketplace with filters (market, manager, cash flowing, type, owner-occupied, seller buyback, no mortgage); share price and avg yield per listing | PUB-OBS | 072 | Snapshot includes non-U.S. listing (CF-09) |
| 3 | Evaluate a property | Property page: photos, description, manager profile, offering details (value, equity, debt, closing costs, LLC formation, reserve), monthly operating statement, yield history, projected-returns calculator, order book tab, Community link, due-diligence documents (Dropbox), investor reviews | PUB-OBS | 035, 049–051, 059, 075 | Calculator text contains internally inconsistent appreciation figures (CF-14) |
| 4 | Create account | "Sign up with your email. Takes about a minute." | PUB-DESC | SRC-004 | — |
| 5 | Verify identity | "A quick one-time check that unlocks investing" (how-it-works) **vs.** KYC only for >$200, other deposit methods and withdrawals (home FAQ). Data: legal name, DOB, SSN/TIN, address, phone, ID images, possible selfie; provider Footprint | PUB-DESC + DOC | 007–010 | **CF-10** — exact trigger unverified |
| 6 | Accept agreements | Terms of Service (site-wide). For property purchases, the platform presents a **"Co-Owners Agreement"** click-through which (per the sampled OA) also binds the buyer to the LLC operating agreement | DOC | 018; SRC-015 Art. I §14(a) | Co-Owners Agreement text not public (G-04) |
| 7 | Fund | Bank transfer ("Deposit"), credit/debit card or Apple Pay at checkout (Stripe), crypto; Unifold handles deposits to the Lofty Wallet | PUB-DESC + DOC | 040 | Fees on card/crypto deposits not stated |
| 8 | Buy | Market order (immediate; "includes a 2.5% fee paid to market makers") or limit order; stated purchase fee 2.5%; non-USDL payment converted to USDL; trade executed by Algorand smart contract; per-investor cap 15% of a property | PUB-DESC + DOC | 029, 030, 037, 056 | Fee interaction unclear (CF-16) |
| 9 | Hold — income | Rent "lands in your account every day around midnight UTC", "whenever the property is earning rent"; reinvest or withdraw | PUB-DESC | 042 | Payout currency not stated (G-06); paused rent example (047) |
| 10 | Hold — information | Property Updates, Community channel per property, manager emails, push notifications (rent received, orders) | PUB-OBS (updates) / PUB-DESC (community, push) | 057, 058 | Community content not observed |
| 11 | Hold — governance | Motion → second → 48h discussion → 72h vote (24h urgent); identity verification required to vote; results recorded on-chain; scaled voting on co-ownership properties | PUB-OBS (results posted) / PUB-DESC (voting UI) | 052–055 | CF-05 |
| 12 | Tax | One 1099-DIV (+1099-B if sales); W-8BEN/W-8BEN-E for treaty-eligible non-US investors; withholding on non-US gains/rent withdrawals | PUB-DESC | 061 | Not assessed |
| 13 | Exit — sell | List shares on the "24/7 exchange" at any price; no holding period; proceeds in USDL; 3% sale fee | PUB-DESC + DOC | 029, 038, 079 | Liquidity depth not public (G-20) |
| 14 | Exit — cash out | USDL→USDC 1:1 via Lofty (possible compliance review, "multiple business days"); USDC→USD via third-party exchanges (terms) **or** bank withdrawal ≤4 business days (marketing) | DOC + PUB-DESC | 038, 039 | **CF-02** |
| 15 | Exit — property-level | Members vote to sell the property; or seller buyback (where offered) | PUB-OBS (property terms) | 050, SRC-004 | — |

## 2. Property-owner (seller) journey

| # | Stage | What happens (as stated) | Visibility | Claim IDs |
|---|---|---|---|---|
| 1 | Apply | Public form: address, contact, property type, occupancy ("Owner-occupied (willing to pay investors a yield)") | PUB-OBS | SRC-006 |
| 2 | Vetting | Background check; inspection and appraisal arranged; due-diligence materials published | PUB-DESC | 046 |
| 3 | Structuring | Deed moved into a Wyoming LLC ("already formed and paid for"); LLC fractionalized into $50 shares (appraised value ÷ $50) | PUB-DESC | 015; CF-12 |
| 4 | Pricing | Seller chooses equity to sell (up to 90%; keep ≥10%) and the price | PUB-DESC | 046 |
| 5 | Sell | Shares go live; seller "receive[s] funds immediately as investors buy"; 3% fee; no closing date; existing mortgage stays | PUB-DESC | 031 |
| 6 | Operate | Seller may keep managing the property and earn a management fee; or a third-party manager is named | PUB-DESC | 048 |
| 7 | Exit / buy back | Seller can buy equity back (terms per property) or sell the property | PUB-DESC / PUB-OBS (Fallwood terms) | 050 |

## 3. Property manager / managing agent (sampled: Rucker)

Posts updates and governance proposals (Lofty posts owner-proposed votes unedited); collects rent; deducts fees;
may be appointed Managing Agent by supermajority vote with authority to bind the LLC toward lenders and title
companies (Rucker OA). — Claim IDs 025, 047, 054, 058. **Property-specific; not generalized.**

## 4. Money-flow diagram (as described in public sources)

Editable Mermaid source. Dashed lines = flows whose mechanics are **not publicly documented**.

```mermaid
flowchart LR
  subgraph Investor
    I[Investor]
  end
  subgraph Rails["Payment rails (DOC: SRC-003)"]
    ST[Stripe: card / Apple Pay / bank]
    UF[Unifold: wallet deposits]
  end
  subgraph Platform["Lofty AI, Inc. interface + Lofty Wallet (non-custodial per terms)"]
    USDL[(USDL dollar token)]
    SC{{Algorand smart contracts\n(order execution)}}
  end
  subgraph Property["Per-property LLC (e.g., Wyoming DAO LLC)"]
    TOK[(Property token / ASA)]
    LLC[LLC treasury]
  end
  S[Selling owner / other investors]
  PM[Property manager / managing agent]
  T[Tenant or owner-occupant]
  L[Secured lender]
  X[Third-party crypto exchange]

  I -- "fiat" --> ST -- "converted to USDL" --> USDL
  I -- "crypto" --> UF --> USDL
  USDL -- "buy order" --> SC
  SC -- "property tokens" --> I
  SC -- "USDL proceeds (minus fees)" --> S
  SC -. "fees accrue to LPs and Lofty (split undisclosed)" .-> Platform
  T -- "rent / seller-paid yield" --> PM
  PM -- "pays expenses, mgmt fees" --> PM
  PM -. "net rent (mechanism undisclosed)" .-> LLC
  L -. "debt service (paid by co-owner in Fallwood)" .-> LLC
  LLC -. "daily distribution (currency not stated)" .-> I
  I -- "sell → USDL → USDC 1:1 via Lofty" --> X
  I -. "bank withdrawal ≤4 business days (marketing; CF-02)" .-> ST
```

| Flow | Documented by | Gap |
|---|---|---|
| Investor fiat → USDL → purchase | Terms §4.2 (E-C01-037) | USDL issuer/reserves (G-05) |
| Trading fees | Terms §1.1; how-it-works (E-C01-029–033) | Split between Lofty, market makers, LPs (G-08) |
| Seller proceeds | Seller page (E-C01-031) | — |
| Rent → investors | How-it-works; Rucker OA (E-C01-042–043) | Path, currency, timing of LLC → investor (G-06) |
| Property expenses / fees | Fallwood statement; Rucker updates (E-C01-035, 047) | Recipients of formation/admin fees (G-07) |
| Cash-out | Terms vs. marketing (E-C01-038–039) | CF-02 |

---

## Recommendation
Use the investor and seller journeys above as the reference sequence when HEARTH drafts its own role-based flows
(WS-E), but rebuild every step from HEARTH's eventual operating model — Lofty's flow is investment-specific and
depends on a token and stable-value-token settlement layer that HEARTH may not use.

## Evidence
Public pages SRC-004–SRC-011, terms/privacy SRC-002–003, Rucker OA SRC-015.

## Risks
Steps 4–14 of the investor journey are company descriptions of logged-in behaviour; two of them conflict (CF-02, CF-10).

## Open questions
| Question | Owner | Next action | Due |
|---|---|---|---|
| Exact KYC trigger and what a non-verified buyer can do | Research analyst | Not observable without account — leave as gap unless HEARTH permits a test account | — |
| How is rent moved from each LLC to investors daily, and in what currency? | Research analyst | G-06 | — |
| What does the Co-Owners Agreement contain? | Research analyst | G-04 | — |
