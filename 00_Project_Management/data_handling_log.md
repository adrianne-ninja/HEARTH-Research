# Data Handling & Research Safeguards Log

Records any event where project information may have left the researcher's machine, plus the safeguards
adopted. Owner: Adrianne (Research analyst). Related tracker items: Q-09, Q-18, Q-19, Q-20, A-013.

---

## DH-001 — Project name in a request header sent to the SEC (2026-11-16)

| Field | Value |
|---|---|
| Date / time | 2026-11-16, ≈21:10 America/Los_Angeles (≈2026-11-17 05:10 UTC) |
| Discovered by | AI research assistant, self-reported in the Lofty pilot summary the same day |
| Severity (researcher assessment) | Low — single request; no document or confidential content transmitted. HEARTH lead to confirm. |
| Status | Contained; safeguards adopted; awaiting HEARTH lead acknowledgement |

### What happened
While re-verifying a public SEC filing (SRC-018), the assistant sent **one** HTTP GET request to
`https://www.sec.gov/Archives/edgar/data/2070515/000207051525000001/primary_doc.xml` with this User-Agent header:

```
HEARTH-research-reader research@example.invalid
```

The SEC asks automated clients to declare who they are in this header. The assistant composed a placeholder
instead of using a neutral client name or asking the researcher first.

### What was transmitted
- The word **"HEARTH"** (project name) and the generic word "research-reader" in the User-Agent header.
- A non-existent placeholder address `research@example.invalid` (`.invalid` is a reserved, non-routable domain; it
  identifies no one).
- The URL of a public SEC document, and — as with every web request — the network's public IP address and standard
  HTTP request metadata.

### What was NOT transmitted
- No HEARTH documents, memo text, tracker content, findings, or file names.
- No personal information: no researcher name, no email address, no company domain, no account identifiers.
- No other request in this session carried the project name. Verified by review: the fetch helper used a neutral
  header (`Mozilla/5.0 (Macintosh) research-reader`) for all other requests; web-search queries and research
  sub-agent instructions contained only public terms about Lofty.

### Assessment
The header reveals only that a client calling itself "HEARTH-research-reader" read one public Form D. It does not
reveal HEARTH's identity, owners, plans or interest beyond that single public document. It does, however, breach the
project rule that the project name must not be included in requests to outside services (CLAUDE.md, Data handling).

A second, related issue: SEC fair-access guidance asks automated clients to provide a real contact; the placeholder
address did not do this. Which identity (if any) may be declared to services that request it is unresolved → **Q-20**.

### Corrective and preventive measures
1. **Neutral header only.** `03_Competitor_Analysis/tools/fetch.sh` fixes the User-Agent to a neutral value and refuses
   to run if a URL or header contains blocked identifiers (project name, internal IDs such as SRC/OM/A/R numbers, and
   personal/company terms kept in the git-ignored `tools/blocklist.local`, so they are never committed).
2. **No self-declared identities.** Requests to services that ask for contact details (e.g., sec.gov) are refused by the
   helper and must be approved by the researcher, using an identity the HEARTH lead authorizes (Q-20).
3. **Pre-retrieval checklist** added to `03_Competitor_Analysis/research_methodology.md` §6.9 and to `CLAUDE.md`:
   tool authorization, site terms, robots.txt, identifier check.
4. **Captures kept local.** Raw page captures moved to the git-ignored `03_Competitor_Analysis/_captures/`.
5. **Disclosure.** Incident reported to the researcher the same day; logged here for the HEARTH lead.

### Open items
| Item | Owner | Next action |
|---|---|---|
| Acknowledge DH-001 and confirm whether any further action is required | HEARTH lead | Review at kickoff (Q-09) |
| Decide what identity, if any, may be declared to services that request contact details | HEARTH lead | Q-20 |
| Confirm whether AI research tools that route page content through an AI provider are approved for public-source research | HEARTH lead | Q-19 |

---

## Other authorization notes (no incident)

| Date | Note | Tracker |
|---|---|---|
| 2026-11-16 | Lofty Terms §4.1 prohibit "data mining, robots, scraping". The pilot read 11 individual public pages and 2 property pages one at a time; no crawling. Whether any automated retrieval is acceptable where terms restrict it is for the HEARTH lead to decide. | Q-19 |
| 2026-11-16 | A research sub-agent requested `lofty.ai/faq`, a path disallowed by robots.txt (it returned 404). Robots.txt is now checked before any request. | — |
| 2026-11-16 | One operating agreement was read via a public Dropbox link posted on a public property page. | Q-18 |
| 2026-11-16 | Public Algorand ledger data was read through a third-party public indexer (algonode.cloud). | Q-19 |
