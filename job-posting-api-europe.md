# Job posting API for Europe: curl and Python examples

Job postings from European employers' own career boards (Greenhouse, Lever, Ashby, Recruitee, Personio, Teamtailor, Workable, SmartRecruiters, Workday), as CSV/JSON Lines files or searchable over MCP. This page is for the hosted data behind [Europe jobs feed](https://hiring.marginnotes.me/feed/?ref=gh-api-usage). To read the public ATS APIs yourself, use [`ats_jobs.py`](ats_jobs.py) in this repository.

| Way in | Key | What you get |
|---|---|---|
| [Sample file](#free-job-postings-sample-csv-or-json-lines) | none | fixed sample of 200 rows (20 rows x 10 countries) |
| [MCP endpoint](#search-europe-job-postings-over-mcp-free-daily-limit) | none | 30 calls a day per IP, 10 rows per call |
| [Trial key](#free-14-day-trial-key-no-card) | free, 14 days | today's full files for Austria, Belgium and Ireland, 30 requests a day |
| [Feed files](#download-the-full-europe-job-postings-feed-paid) | paid | all open roles in the feed, 29 EUR for 30 days |

## Limits, before you build on it

- **No job descriptions.** You get company, title, department, location, remote flag, dates and the URL of the original posting.
- **7 daily snapshots.** Only the last 7 daily snapshots are kept (collection started 21 December 2026); there is no older history.
- **Workday is capped** at the first 200 roles per employer.
- **Public display must link to the original posting** (the `url` field). Do not resell the raw files as a competing data feed.
- It is not every job in Europe: only the boards in our directory. No LinkedIn, Indeed or agency-portal scraping. A board that fails one day is retried the next.

## Free 14-day trial key (no card)

Get a key with the button on the [feed page](https://hiring.marginnotes.me/feed/?ref=gh-api-usage), or from the terminal. No card and no email.

```bash
curl -s -H "Content-Type: application/json" -d '{"src":"gh-api-usage"}' https://hiring.marginnotes.me/feed/api/trial
```

The answer holds your key and its last day. Save it: it cannot be sent again. Then:

```bash
export FEED_KEY="trial-..."
curl -s -H "Authorization: Bearer $FEED_KEY" "https://hiring.marginnotes.me/feed/api/AT.csv?rows=5"
curl -s -H "Authorization: Bearer $FEED_KEY" -o at.csv.gz https://hiring.marginnotes.me/feed/api/AT.csv.gz
```

`?rows=5` prints five rows spread through the file as plain text; without it you get the whole file. The trial covers `AT`, `BE` and `IE` (`.csv.gz` or `.jsonl.gz`), 30 requests a day. Other countries, `all` and `new` answer `403`, and a key past its last day answers `402`, both with the link to buy. At most 3 new keys a day per network. Stored with a trial: a hash of the key, its dates, the `src` tag, request counts and which files outside the trial it asks for.

```python
import csv, gzip, io, os, urllib.request

req = urllib.request.Request("https://hiring.marginnotes.me/feed/api/AT.csv.gz",
                             headers={"Authorization": "Bearer " + os.environ["FEED_KEY"],
                                      "User-Agent": "ats-jobs-examples"})
with urllib.request.urlopen(req) as r:
    rows = list(csv.DictReader(io.StringIO(gzip.decompress(r.read()).decode())))
print(len(rows), "open roles in Austria")
for j in rows[:3]:
    print(j["company"], "|", j["title"], "|", j["url"])
```

## Free job postings sample (CSV or JSON Lines)

```bash
curl -sf -o sample.csv "https://hiring.marginnotes.me/feed/sample.csv?ref=gh-api-usage"
head -n 4 sample.csv
```

```python
import json, urllib.request

req = urllib.request.Request("https://hiring.marginnotes.me/feed/sample.jsonl?ref=gh-api-usage",
                             headers={"User-Agent": "ats-jobs-examples"})
with urllib.request.urlopen(req) as r:
    jobs = [json.loads(line) for line in r]
print(len(jobs), "jobs,", len({j["country"] for j in jobs}), "countries")
for j in jobs[:3]:
    print(j["country"], j["company"], "|", j["title"], "|", j["url"])
```

Columns: `id, first_seen, country, company, title, department, location, remote, employment_type, posted_at, url, ats, board`.

## Search Europe job postings over MCP (free daily limit)

Endpoint: `https://hiring.marginnotes.me/mcp` (Streamable HTTP, no login). Tools: `search_jobs`, `hiring_companies`, `company_hiring`, `list_countries`. Free use is 30 calls a day per IP with 10 rows per call (reset 00:00 UTC), 60 requests a minute. Add it to an MCP client by URL, or call it directly:

```bash
curl -sf https://hiring.marginnotes.me/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_jobs","arguments":{"keyword":"data engineer","country":"SE","limit":3}}}'
```

```python
import json, urllib.request

def call(tool, **arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": tool, "arguments": arguments}}
    req = urllib.request.Request("https://hiring.marginnotes.me/mcp", json.dumps(body).encode(),
                                 {"Content-Type": "application/json",
                                  "Accept": "application/json, text/event-stream",
                                  "User-Agent": "ats-jobs-examples"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)["result"]["content"][0]["text"]

print(call("hiring_companies", keyword="data engineer", country="FI", limit=5))
```

## Download the full Europe job postings feed (paid)

A [30-day pass](https://hiring.marginnotes.me/feed/?ref=gh-api-usage) (29 EUR) gives a license key by email. Use it in place of the trial key; the limit is 500 requests a day per key. A missing or wrong key gets `403`. Files: `all`, `new` (first seen today), one per country code (`SE`, `DE`, ...) and `EU-REMOTE`, each as `.csv.gz` or `.jsonl.gz`. New files are ready by 07:00 Helsinki time.

```bash
export FEED_KEY="YOUR-LICENSE-KEY"
curl -sf -H "Authorization: Bearer $FEED_KEY" https://hiring.marginnotes.me/feed/api/manifest
curl -sf -H "Authorization: Bearer $FEED_KEY" -o new.csv.gz https://hiring.marginnotes.me/feed/api/new.csv.gz
gunzip -c new.csv.gz | head -n 4
```

An older snapshot: add `?date=YYYY-MM-DD` (one of the kept snapshots, at most 7).

```python
import csv, gzip, io, os, urllib.request

req = urllib.request.Request("https://hiring.marginnotes.me/feed/api/SE.csv.gz",
                             headers={"Authorization": "Bearer " + os.environ.get("FEED_KEY", "YOUR-LICENSE-KEY"),
                                      "User-Agent": "ats-jobs-examples"})
with urllib.request.urlopen(req) as r:
    rows = list(csv.DictReader(io.StringIO(gzip.decompress(r.read()).decode())))
print(len(rows), "open roles in Sweden")
for j in rows[:3]:
    print(j["company"], "|", j["title"], "|", j["url"])
```

## Support

The examples are free and MIT licensed. If they saved you time: https://buymeacoffee.com/wikssq
