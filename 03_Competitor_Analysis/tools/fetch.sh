#!/bin/bash
# Guarded single-page fetch for competitor research (research_methodology.md §6.9–6.10).
#
# usage: fetch.sh <outdir> <name> <url>
#
# Safeguards:
#  - Fixed, neutral User-Agent. Never edit it to include a project name, person, email or organization.
#  - Refuses to run if the URL contains a blocked identifier (project name, people, internal IDs).
#  - One page per call; no crawling, no recursion, no login/cookies.
#  - Before using this on a new site: check robots.txt and the site's terms (Pre-retrieval checklist, §6.9).
#  - Sites that ask automated clients to declare contact details (e.g., SEC EDGAR): do NOT invent or
#    insert contact details — stop and ask the researcher / HEARTH lead (tracker Q-20).

UA='Mozilla/5.0 (Macintosh) research-reader'
# Generic project identifiers. Personal names, emails and company domains are kept in the
# git-ignored file blocklist.local (one extended-regex alternative per line) next to this script.
BLOCK='hearth|SRC-0|OM-0|A-0[0-9][0-9]|R-0[0-9][0-9]'
LOCAL="$(dirname "$0")/blocklist.local"

if [ "$#" -ne 3 ]; then echo "usage: fetch.sh <outdir> <name> <url>"; exit 2; fi
if [ ! -f "$LOCAL" ]; then echo "REFUSED: $LOCAL missing — create it with personal/company terms first"; exit 5; fi
if echo "$3 $UA" | grep -q -i -E "$BLOCK"; then
  echo "REFUSED: request contains a blocked identifier"; exit 3
fi
if echo "$3 $UA" | grep -q -i -E -f "$LOCAL"; then
  echo "REFUSED: request contains a blocked identifier"; exit 3
fi
case "$3" in
  *sec.gov*) echo "REFUSED: sec.gov asks automated clients for contact details — ask the researcher first (Q-20)"; exit 4;;
esac
cd "$1" || exit 1
curl -sL --max-redirs 3 -A "$UA" -o "$2.html" -w "$2 %{http_code} %{url_effective} %{size_download}\n" "$3"
