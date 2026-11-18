# Propy (C-03) — Executive Summary

*Researched 2026-11-17 from public sources · no legal conclusions; no HEARTH model implied.*
Details: `evidence_log.md` (`E-C03-###`).

**Limitation.** Propy's Terms prohibit automated crawling or querying, so after the terms check **no Propy-authored
page was read** (DH-004). Findings come from the Terms (operator identity) and from trade and press reports of
Propy's statements, 2022–2026.

## What Propy is: classification (resolves A-010 provisionally)
**Primarily a real-estate transaction infrastructure provider.** It combines three things:
1. **Licensed title and escrow businesses.** These are being grown by acquisition (Alabama and Florida firms), backed by
   a reported $100m facility [E-C03-013/014/015].
2. **Closing-workflow software** for agents and brokers, from offer to deed recording, including an AI "escrow
   officer" [E-C03-004/017/020].
3. **On-chain recording.** The deed is recorded "both on the blockchain and with the local county". There was a 2022
   NFT-linked home sale [E-C03-005/006/010/011].

**It is not a fractional-investment competitor in any source read** [E-C03-023]. The tracker category "Real-estate
transactions" is supported. The memo's grouping under tokenization is explained by its NFT and on-chain title work,
not by investment products. → A-010 resolved as *Inferred, provisional*, pending manual reading of Propy's own pages.

**Relationship to HEARTH: technology comparable and potential infrastructure provider.** It is a direct competitor
only if HEARTH's MVP were a general home-transaction platform, which is not among the four candidate paths.

## Business questions

| Topic | Finding | Strength |
|---|---|---|
| Target customers | Agents and brokers, buyers and sellers; from 2026 also institutional real-estate clients [E-C03-004/022] | Press |
| Revenue and fees | **No fee disclosed.** Inferred: title/escrow fees plus software; the AI's general information function is free [E-C03-019/024] | Gap G-01 |
| Transaction management | Offer-to-close workflow; AI agent handles contracts, compliance, communications and fund transfers; claimed ~70% workflow reduction (unverified) [E-C03-017/018/020] | Press, self-reported |
| Digital title / transfer | County recording continues alongside an on-chain record; the legal effect of the on-chain record is not stated [E-C03-006] | Press; gap G-02 |
| Blockchain / smart contracts | Smart contracts described as playing "the role of the escrow" (2022); Ethereum-based contracts (2022) [E-C03-005/012] | Press |
| Escrow, payments, settlement | Licensed escrow; fund transfers in traditional and crypto payments [E-C03-013/017]. Crypto custody partnership = UV lead | Press |
| Identity and property verification | **Not evidenced** (G-04) | Gap |
| NFT / tokenization | One documented NFT-linked sale ($653,163 / 210 ETH, Florida, 2022). The NFT is "digital proof-of-ownership"; its relation to the deed is unstated [E-C03-010/011] | Press |
| Regulatory dependencies | State title and escrow licensing (acquiring licensed firms is the stated route), county recording, settlement rules (RESPA is mentioned in coverage) | Press; legal meaning → counsel |

## Technologies potentially relevant to HEARTH regardless of operating model (hypotheses, for WS-F)
- **A licensed title/escrow partner with a digital closing workflow.** All four paths need title transfer and someone
  holding funds or title (R-009, R-011, R-022). Propy is one candidate provider type: buy, not build (F-007, F-033).
- **An on-chain record kept alongside county recording.** This could be an optional audit trail that does not replace
  the legal record. It fits the memo's rule that blockchain stays *conditional* (F-054). Its legal meaning is a
  counsel question (R-030).
- **Workflow automation for escrow and closing.** This is relevant to the admin console and audit log (F-008/F-009) and
  to manual-pilot staffing (V-090).
- **Crypto settlement through licensed escrow.** This is only relevant if HEARTH accepts crypto, which is deferred
  (F-053).

## Top conflicts and gaps
- **CF-02:** an unsupported claim that wire fraud is "virtually impossible".
- **G-01 High:** fees.
- **G-02 High:** the legal status of the on-chain record and the NFT.
- **G-03 Medium:** licensed states.
- **G-04 Medium:** verification and KYC steps.
