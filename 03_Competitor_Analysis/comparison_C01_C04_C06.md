# Preliminary Comparison — Lofty (C-01) · Omaze (C-04) · St. Jude Dream Home (C-06)

> **Correction 2026-11-16 (T-027):** demand-risk wording now separates *documented commitments* from *assumptions*; spend caps, early-entry prizes, subscriptions and winner-selection features reclassified as model-dependent; an unsupported statement about Lofty never purchasing properties removed. Conflicts and gaps unchanged.

| Field | Value |
|---|---|
| Status | **Preliminary, decision-oriented** — 2026-11-16, after Batch 1. Built only from the three evidence logs |
| Purpose | Show the commercial and operational differences between an investment platform, a commercial prize draw and a charity raffle, to frame HEARTH's research questions. **Not** a recommendation of any operating model; **no legal conclusions** |
| Grouping rule | Lofty = tokenization/investment comparable; Omaze and St. Jude = real-estate prize comparables. No combined market or performance figures (SRC-001 p.2) |
| Scope of each column | Lofty: platform + 2 sampled properties (2026). Omaze: **Omaze UK Limited, Great Britain, 2026** only. St. Jude: national program + Atlanta GA 2026, Louisville KY 2026, Central Valley CA 2027 |
| Evidence key | Claim IDs (`E-C01/C04/C06-###`). *Italic* = Inferred or unverified. **Gap** = not established |

## 1. Side-by-side

| Question | Lofty (investment) | Omaze UK (commercial prize draw) | St. Jude (charity raffle) |
|---|---|---|---|
| Who operates | Lofty AI, Inc. (marketplace); per-property LLCs (001, 017) | Omaze UK Limited, non-charity promoter (001, 007) | ALSAC/St. Jude conducts and benefits (001) |
| Customer | Retail investors, US + international (007) | UK residents 18+ (009) | U.S. residents 18+ in local markets (012) |
| What the customer gets | LLC membership + economic share + token (013–019) | Entries in a prize draw; equal-chance free postal route (008, 012) | $100 raffle ticket; tiered extra prizes by purchase date (008, 026) |
| Ongoing relationship | Yes — rent, votes, resale | No — one-off chance (subscriptions for cash draws) | No — one-off chance |
| Who provides the property | Third-party sellers keep ≥10% (046) | Omaze; **holder before transfer = gap** (026; G-01) | Builders donate time and materials; **land/ownership = gap** (004–006; G-01) |
| Who pays | Investors (share price + 2.5%/3% fees); sellers 3% (029, 031) | Entrants (fees; cap £500/month); postal free (011, 012) | Ticket buyers $100; in-kind sponsors (008, 003) |
| Operator income | Trading and seller fees (disclosed rates) | Entry revenue minus prize/charity/costs — **amount undisclosed** (G-02) | None commercial identified; nonprofit proceeds undisclosed (019; G-04) |
| Charity money | None | **£1,000,000 guaranteed per draw**; *17% of sales = press only* (017, 020) | "All of the proceeds go directly to St. Jude" (019) |
| Sponsor contributions | None | None identified | Central: builder, national/multi-market sponsors, local prize donors (003–007) |
| Prize/property cost bearer | Offering costs shown at property-LLC level (E-C01-035) | Rules commit Omaze to stamp duty, transfer costs, £250k running-cost cash (028, 029); who funds the house purchase = gap | In-kind contributions documented (builder time/materials, products, extra prizes); land, cash costs and shortfall exposure **undisclosed** |
| **Low-demand outcome** | *Inferred:* unsold shares remain with the listing seller — not documented | **Documented commitment:** guaranteed winner + £1m charity "no matter what happens"; **also documented:** rights to alter/withdraw/substitute (CF-01). Actual financial exposure **not demonstrated** | *Inferred:* drawing proceeds ("fewer tickets… chances improve") (016–017). **Who absorbs a shortfall is not documented** (G-02) |
| Refunds | Not applicable (resale) | *No refunds after close* — single read (037) | **Gap** (G-03) |
| Winner / transfer | n/a | Random draw, scrutineer, verification; title transferred directly within ~90 days (026, 033–034) | Televised named announcement; winner pays home taxes before delivery (015, 018) |
| Key dependency | Securities posture (DFPI 2022 order, findings not admitted or denied); USDL custody | Prize-draw characterization; property acquisition/conveyancing; Fundraising Regulator registration | State-by-state raffle authority; charity partner; builder donations; channel limits (no online in CA) |
| Biggest unresolved question | What investors legally hold; custody | Who holds the house; economics | Ownership, ticket caps, under-sale, refunds |

## 2. Commercial and operational differences that matter for HEARTH

1. **Who carries demand risk — documented vs. assumed.** *Documented:* Omaze's rules commit it to a winner and a £1m
   charity amount regardless of sales (while reserving alteration rights); St. Jude documents in-kind builder and sponsor
   contributions; Lofty documents investor loss risk in its disclaimers. *Not demonstrated for any of the three:* the actual
   financial loss borne in a shortfall. *Assumed/inferred only:* Lofty sellers keep unsold shares; St. Jude draws proceed when
   sales fall short. → HEARTH's WS-D model must name who funds the prize if demand is low. *(Hypothesis)*
2. **Where the money goes.** Only Omaze shows an explicit operator-income layer between customers and charity; St. Jude
   presents all proceeds as charitable; Lofty earns transaction fees. → The revenue mechanics HEARTH can use depend on the
   path chosen (A-008). *(Hypothesis)*
3. **What property cost structure looks like.** Omaze pays for the house plus a large winner-cost package (stamp duty,
   conveyancing, £250k running costs); St. Jude documents donated builder time and materials (land and cash costs undisclosed); Lofty's public pages describe third-party sellers listing equity — whether Lofty itself ever acquires properties was **not established**. *(Evidence: E-C04-028/029; E-C06-004–006; E-C01-046)*
4. **Regulatory surface.** Lofty: securities questions. Omaze UK: prize-draw characterization with a free entry route.
   St. Jude: a licence or authority per state/market. These are different counsel workstreams. *(No legal conclusion; R-015, R-020, R-021)*
5. **Customer relationship.** Lofty creates a long-term owner relationship (governance, payouts, tax forms); prize models are
   one-off transactions with a single winner relationship. This drives very different MVP scope. *(Hypothesis)*

## 3. Features: reusable across paths vs. model-specific (hypotheses)

| Feature | Lofty | Omaze | St. Jude | HEARTH use |
|---|---|---|---|---|
| Property intake & verification package | ✓ | (implied) | (builder-led) | **Model-agnostic MVP candidate** |
| Property page with documents and clear terms | ✓ | ✓ | ✓ | Model-agnostic |
| Eligibility / identity checks | KYC | Age + residency | Age + residency + state rules | Model-agnostic (scope by path) |
| Spend or purchase limits | 15% cap | £500/£250 monthly | 50 per transaction | **Model-dependent** (form and need set by path and counsel) |
| Early-entry / purchase-date prizes | — | Bundles/launch offers | ✓ | **Model-dependent** (prize paths only; counsel) |
| Free alternative entry route | — | ✓ | — | OM-01-specific |
| Subscriptions | — | Monthly cash-draw subscription | — | **Model-dependent** |
| Winner selection & announcement (random draw, scrutineer, televised draw) | — | ✓ | ✓ | **Model-dependent** (draw vs. skill judging vs. none) |
| Winner cost package (transfer taxes, costs) | — | ✓ | Winner pays taxes | Prize paths — design choice |
| Title-transfer workflow | LLC | Direct transfer ≤90 days | Award at giveaway | All paths — partner needed |
| Governance, payouts, resale | ✓ | — | — | OM-04-only |
| Per-market licence display | — | — | ✓ | OM-02-specific |

## 4. Evidence confidence

| Platform | Claims | Independent records | Second-read confirmations | Critical gaps |
|---|---|---|---|---|
| Lofty | 80 | 6 IR + 3 IC | n/a (saved captures; 94 excerpts checked) | 1 (regulatory basis) |
| Omaze UK | 43 | 3 IR + 1 IC | 16 claims | 1 (who holds the house) |
| St. Jude | 32 | 0 | 22 claims | 2 (ownership; under-sale) |

---

## Recommendation
Use this comparison to frame Week 2 counsel questions (R-015, R-020–R-023) and WS-D's "who funds the prize / bears the loss"
scenarios. Before relying on the prize columns, close the three Critical gaps by **manual** reading of Omaze's FAQ/rules and
St. Jude's terms, and review Omaze UK's filed accounts.

## Evidence
`Lofty/evidence_log.md`, `Omaze/evidence_log.md`, `St_Jude_Dream_Home/evidence_log.md`.

## Risks
- Only one current Omaze unit and three St. Jude campaigns were examined; other units/markets may differ.
- St. Jude's binding terms were not usable; prize-model ownership and under-sale rules are the weakest evidence here.

## Open questions
Q-19 (tool authorization); G-01/G-02 (Omaze); G-01/G-02/G-03 (St. Jude); R-020–R-023 for counsel.
