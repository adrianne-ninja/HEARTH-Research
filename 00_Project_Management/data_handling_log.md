# Data Handling & Research Safeguards Log

Records any event where project information may have left the researcher's machine, plus the safeguards
adopted. Owner: Adrianne (Research analyst). Related tracker items: Q-09, Q-18, Q-19, Q-20, A-013.

---

## Retrieval method status (as of 2026-11-17)

| Method | Status | Reason / authority |
|---|---|---|
| Scripted single-page fetch (`tools/fetch.sh`, curl) | **Suspended** | Excluded by researcher instruction (2026-11-17); Q-19 confirmation covers web search + page reading only |
| Public APIs (e.g., blockchain indexers) | **Suspended** | Excluded by researcher instruction (2026-11-17) |
| SEC EDGAR automated requests | **Suspended** | Q-20 open (DH-001) |
| Automated reads of omaze.co.uk | **Suspended** | Terms of Use prohibit automated access (DH-003); Q-19 |
| Agent reads of robots-disallowed paths on any site | **Prohibited** | DH-002; methodology §6.11 |
| Web search + page-reading tools with explicit URL allow-list | **Authorized** — Q-19 confirmed by HEARTH lead (reported by the researcher 2026-11-17; decision date and approver name not yet recorded). Batch 1 used them under A-017 | Q-19 (A-019) |
| Automated reads of realt.co | **Stopped** — site returned HTTP 403 to automated requests (2026-11-17); not bypassed; manual reading only | Batch 2 |
| Automated reads of hgtv.com rules/FAQ/winners/terms | **Stopped** — HTTP 403 (2026-11-17) although robots.txt permits the paths; manual reading only | Batch 2 |
| outliermedia.org, medium.com, clickondetroit.com | **Not read** — robots.txt disallows Claude/anthropic agents | Batch 2 |
| Automated reads of propy.com | **Stopped** — Terms prohibit automated crawling/querying (DH-004); manual reading only | Batch 3 |
| wrtv.com, wishtv.com, coindesk.com | **Not read** — robots.txt disallows Claude/anthropic agents | Batch 3 |
| money.cnn.com, wqad.com, therepublic.com, globenewswire.com | **Not read** — 503/403 to automated requests; not retried beyond one attempt | Batch 3 |
| Automated reads of arrived.com and help.arrived.com | **Stopped** — Terms §7.7 prohibit robots/automatic access (DH-005); manual reading only | Batch 4 |
| help.raffall.com, raffall.com terms; nationalmortgageprofessional.com | **Not read** — 403 or empty pages; not bypassed | Batch 4 |
| techcrunch.com; fundraising.co.uk | **Not read** — robots disallows ClaudeBot/anthropic-ai; content-signal `ai-input=no` | Batch 4 |
| Manual reading by the researcher in a browser | Available | Not automated retrieval; site terms still apply |

Workstream C work from 2026-11-16 uses existing research and the memo only — no retrieval.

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

## DH-002 — Robots-disallowed page read by a research sub-agent (St. Jude, 2026-11-16)

| Field | Value |
|---|---|
| What happened | A page-reading sub-agent, told not to fetch robots-disallowed paths, fetched `https://www.stjude.org/give/dream-home/content-library/terms-conditions/terms-and-conditions.html`, which matches `Disallow: */content-library/` in stjude.org/robots.txt. The agent self-reported the deviation |
| Data transmitted | One ordinary page request for a public page; no HEARTH information in the request |
| Handling | Content **quarantined**: not used in any claim, summary or tracker entry (SRC-044). Points that depended on it are recorded as gaps for manual review by the researcher |
| Prevention | Follow-up agents received an **explicit URL allow-list** and were told not to follow links; methodology §6.9 updated (v1.2) |
| Status | Contained; HEARTH lead to note |

## DH-003 — Omaze UK Terms of Use prohibit automated access (2026-11-16)

| Field | Value |
|---|---|
| What happened | During Batch 1, page-reading agents read ~10 public omaze.co.uk pages. A first read of Omaze's Terms of Use (§10J, not confirmed on a second read) prohibits using "any robot, spider, or other automatic device, process, or means to access the Services for any purpose" |
| Assessment | The clause was discovered inside the pages being read. Agents read individual pages one at a time; no crawling. Whether any AI page-reading tool is acceptable on such sites is the open Q-19 decision |
| Handling | **No further automated retrieval from omaze.co.uk** pending Q-19; remaining Omaze gaps routed to manual review |
| Status | Open — HEARTH lead decision (Q-19) |

---

## DH-004 — Propy Terms prohibit automated crawling or querying (2026-11-17)

| Field | Value |
|---|---|
| What happened | During Batch 3, the §6.9 terms check read Propy's Terms and Conditions once (propy.com robots.txt returned an HTML page with no directives). §7(C) states: "You may not automatedly crawl or query the Services for any purpose or by any means"; §4(A) also prohibits robots, spiders, crawlers and scrapers |
| Assessment | Only the terms page itself was read, as the checklist requires; no other propy.com page was requested |
| Handling | **No further automated reads of propy.com.** Propy research used trade and press sources only; Propy-authored pages routed to manual review |
| Status | Closed (handled per methodology §6.11) |

---

## DH-005 — Arrived Terms prohibit automated access (2026-11-17)

| Field | Value |
|---|---|
| What happened | During Batch 4, the §6.9 terms check read Arrived's Terms of Service once. §7.7 prohibits using "any robot, spider or other automatic device, process or means to access the Services for any purpose" |
| Assessment | Only the terms page was read (an earlier attempt at /terms returned 404). No product, help or fee page on arrived.com or help.arrived.com was requested |
| Handling | **No further automated reads of arrived.com or help.arrived.com.** Arrived research used a Washington regulator order (PDF saved by the fetch tool; text extracted locally, offline) and trade press |
| Status | Closed (handled per methodology §6.11) |

---

## Other authorization notes (no incident)

| Date | Note | Tracker |
|---|---|---|
| 2026-11-16 | Lofty Terms §4.1 prohibit "data mining, robots, scraping". The pilot read 11 individual public pages and 2 property pages one at a time; no crawling. Whether any automated retrieval is acceptable where terms restrict it is for the HEARTH lead to decide. | Q-19 |
| 2026-11-16 | A research sub-agent requested `lofty.ai/faq`, a path disallowed by robots.txt (it returned 404). Robots.txt is now checked before any request. | — |
| 2026-11-16 | One operating agreement was read via a public Dropbox link posted on a public property page. | Q-18 |
| 2026-11-16 | Public Algorand ledger data was read through a third-party public indexer (algonode.cloud). | Q-19 |
| 2026-11-16 | Batch 1 (Omaze, St. Jude) used web search and public page-reading tools only, on the researcher's instruction; no scripted retrieval, no SEC requests. ProPublica's nonprofit search path is robots-disallowed and was not used. | Q-19, Q-20 |
