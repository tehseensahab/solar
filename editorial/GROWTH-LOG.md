# Growth log

One entry per week (Monday–Sunday), newest first. Record what we measured, what we changed or tried, and what to check next.
Keep it short: numbers, links, decisions. Article-level notes stay in `editorial/fact-checks/`; content plans stay in `content-plan/`.

Each entry:
- **Search (GSC, sc-domain:solarexaminer.com):** clicks, impressions, avg position for the week vs the week before; index status of key URLs
- **Links:** outreach sent, replies, links won (URL, linking page, follow/nofollow)
- **Shipped:** site changes and articles that matter for growth (PR numbers)
- **Next:** what to check or do, with dates

---

## 2026-W49 (Nov 30 – Dec 6)

**Search (GSC).** Nov 26 – Dec 2 (latest data): 1 click, 2 impressions, avg position 3.5. Week before (Nov 19–25): 0 clicks, 14 impressions.
Last 28 days (Nov 5 – Dec 2): 2 clicks, 23 impressions, vs 38 clicks, 1,658 impressions in the 28 days before.
Search impressions fell from roughly 150–250/day to near zero on Oct 17–18, 2026, and have not recovered.
URL Inspection (Dec 4): `/` indexed (crawled Nov 29). `/rates/florida/` "Crawled – currently not indexed" (last crawl Oct 21).
`/posts/florida-electricity-rate-changes-2026/` "Crawled – currently not indexed" (last crawl Oct 1). No `/rates/` URL has had an
impression since Sep 1. No technical block (robots, noindex, canonical all fine).
Google lists `https://solarexaminer.com/posts/slug/` as a page referring to the homepage; it already 301s to `/rates/` (static/_redirects), so this is a stale crawl, no fix needed.

**Diagnosis.** The Nov 21–25 recovery check from the Nov 11 indexing plan failed. Per that plan, the cause is site authority and
quality, not duplicates. Priority is earning real referring links, not publishing more pages.

**Shipped.**
- `/rates/` tracker: sortable 50-state table (rank, change in % and on 1,000 kWh), largest increases/decreases, downloadable CSV at
  `/rates/us-residential-electricity-prices-by-state.csv` (built from `data/eia_prices.yaml` on every deploy, so the monthly refresh
  updates it), "Use this data" citation block, Dataset schema (CC BY 4.0). Layout change approved by the owner in chat, Dec 4.

**Links.** Outreach started Dec 4: local energy/consumer reporters in the 10 states with the largest year-over-year increases.
Pitch drafts and target list: `editorial/outreach/2026-12-rate-tracker.md`. Sent: 2 (Dec 4: Civil Beat, Columbus Dispatch; from Gmail, signed editorial@). Replies: 0. Links won: 0.
Tracker live Dec 4 (PR #100); CSV verified 200.

**Next.**
- Request indexing for `/rates/` and `/rates/florida/` in the GSC UI.
- Send pitches (5/day). Log sends and replies here.
- Sign up as a source on Source of Sources, Qwoted and Featured; answer relevant requests daily.
- Re-check GSC impressions and `/rates/` index status on Dec 18.
- After EIA's next Electric Power Monthly release, run the monthly refresh; the tracker and CSV update with it. Re-pitch with the new month.
