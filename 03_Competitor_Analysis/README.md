# Workstream B — Competitor & comparable-platform benchmarking

## Scope (Verified from memo, SRC-001 p.2)

- Research tokenization/investment comparisons (memo examples: Lofty, RealT, Propy) separately from real-estate prize comparisons (memo examples: Omaze, HGTV Dream Home, St. Jude Dream Home).
- Compare value proposition, target market, customer journey, revenue logic, property sourcing, payment flows, verification, communications and visible product features.
- Distinguish what a competitor offers from what HEARTH may legally or technically be able to offer.

## Expected output

8–12 organization comparison matrix, screenshots/links, key learnings and differentiation opportunities.

## Method and folder structure

Follow `research_methodology.md` (20 dimensions, evidence labels + claim type, source tiers, conflict handling,
verification checklist). Each competitor gets its own folder:

```
03_Competitor_Analysis/
  research_methodology.md
  <Organization>/
    evidence_log.md        ← sources, claims (E-C##-###), conflicts, gaps, official links for screenshots
    company_profile.md     ← 20-dimension profile (start from templates/competitor_profile_template.md)
    customer_journey.md    ← public vs. unverified logged-in journey; money-flow diagram
    hearth_implications.md ← competitor capability vs. what HEARTH may offer (hypotheses/questions only)
    executive_summary.md   ← 1–2 page decision summary
  tools/                   ← guarded fetch helper, HTML-to-text, excerpt checker, stats
  _captures/               ← raw source captures per competitor (git-ignored, local only)
```

Research pathways (methodology §10): **A** fractional investment · **B** commercial sweepstakes/prize ·
**C** charity-led raffle. Complete the pre-retrieval checklist (§6.9) before any automated request.

Screenshots, if captured, go in `<Organization>/screenshots/` named `C-##_<page>_<YYYY-MM-DD>.png`.

## Status

| Field | Value |
|---|---|
| Owner | Adrianne (Research analyst) |
| Created | 2026-11-16 |
| Methodology | v1.1 (2026-11-16, after quality review); HEARTH lead review pending (A-015) |
| C-01 Lofty | **Pilot complete and audited 2026-11-16** — `Lofty/` incl. `executive_summary.md` |
| C-02 – C-12 | Not started |
| Source | SRC-001 (assignment memo), p.2; competitor sources SRC-002 – SRC-024 |

Every output in this folder ends with **Recommendation / Evidence / Risks / Open questions** (SRC-001 p.5).
