# Rafflebox (C-10) — Executive Summary

*Charity raffle platform (service provider) · Canada · researched 2026-11-17 from its own public pages · replacement
for Raffall (insufficiently documented) · no legal conclusions.* Details: `evidence_log.md` (`E-C10-###`).

## What it shows
Rafflebox runs **raffle infrastructure, not raffles**:
- **Licence holder:** each charity or non-profit holds its own provincial lottery licence [E-C10-003].
- **Rafflebox's registration:** Rafflebox is a registered charitable-gaming *supplier* across Canada and in some U.S.
  states [E-C10-002].
- **Ticket money:** goes through the organization's own Stripe account into its own bank account. Rafflebox "cannot
  access this account" [E-C10-005/006/007].
- **Rafflebox's revenue:** an annual software subscription plus raffle fees invoiced after the raffle. Amounts are
  unpublished [E-C10-008/009].
- **Prizes:** supplied by the organization [E-C10-012].
- **Trust devices:** GLI-31 certification and a certified random number generator [E-C10-010].

## Business questions (Model 04 service-provider lens)

| Topic | Finding |
|---|---|
| Platform model | SaaS plus payments integration for licensed organizations |
| Host / participant / platform relationship | Charity = licensee and seller; buyers deal with the charity's raffle; Rafflebox = registered supplier |
| Who provides and owns the prize | The organization |
| Entry and fees | Ticket packages set in the charity's licence application; Rafflebox fees under contract |
| Platform revenue | Subscription + post-raffle fees (amounts unknown) |
| Payment handling | Organization's Stripe → organization's bank; Rafflebox has no access |
| Thresholds, under-sale, refunds | **Not stated** on the pages read (G-02) |
| Winner verification / prize delivery | Certified RNG draw; delivery not described |
| Jurisdiction / regulatory | Provincial licences for organizations; supplier registration for Rafflebox |
| Property prizes | None mentioned |

## Could HEARTH be infrastructure instead of a prize operator? (hypotheses)
This is the clearest **asset-light** pattern in the competitor set:
- HEARTH would carry **no property and no ticket money**.
- Revenue would come from service fees.
- Capital needs would be limited to the platform and compliance.

Constraints:
1. **A charity must hold the licence and run the raffle.** Whether a commercial supplier may be paid, and how, depends
   on the jurisdiction (R-025). Supplier registration may itself be required (new R-031).
2. **Revenue is a fee per raffle or subscription**, not a share of property economics. Pricing evidence is missing
   (G-01).
3. **Property prizes would still need a source.** A home-lottery charity, builder or donor provides the house; HEARTH
   could add property sourcing as a separate service (St. Jude's builder pattern). That is untested.
4. **This variant serves charities, not property owners or investors.** The customer and sales motion are B2B (H-006).
