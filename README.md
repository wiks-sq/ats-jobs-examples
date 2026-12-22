# ats-jobs-examples

Pull every open job from a company career board using the **public job-board APIs** of Greenhouse, Lever, Ashby, Recruitee, Personio, SmartRecruiters and Teamtailor. One standard-library Python file, no API keys.

```bash
python3 ats_jobs.py greenhouse:wolt lever:palantir ashby:ramp recruitee:bunq personio:personio
```

One JSON line per job: `ats, company, title, location, url, posted`.

Using the hosted data instead: [Job posting API for Europe: curl and Python examples](job-posting-api-europe.md) (free 14-day trial key, sample, MCP, paid feed).

## Endpoints used

| ATS | Endpoint |
|---|---|
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/{slug}/jobs` |
| Lever | `https://api.lever.co/v0/postings/{slug}?mode=json` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/{slug}` |
| Recruitee | `https://{slug}.recruitee.com/api/offers/` |
| Personio | `https://{slug}.jobs.personio.de/xml` |
| SmartRecruiters | `https://api.smartrecruiters.com/v1/companies/{slug}/postings` |
| Workable | `https://apply.workable.com/api/v1/widget/accounts/{slug}` |
| Teamtailor | `https://{slug}.teamtailor.com/jobs.json` (JSON Feed, paged via `next_url`; `jobs.rss` stops at 100 items) |

The slug is the part of the careers URL after the ATS domain (`boards.greenhouse.io/wolt` -> `wolt`).

## The hard part is the company list, not the code

Finding which companies use which ATS is the real work. If you want a ready, verified directory of 8,000+ European boards, normalised into one schema, de-duplicated, with an "only new since last run" mode and country filter, there is a hosted version on Apify: [Europe ATS Jobs Feed](https://apify.com/wikssq/europe-ats-jobs-feed?fpr=github-examples). It is pay per result, and you can also call it from n8n, Make, Zapier or an MCP client.

## Free company lists

- [`data/teamtailor-sweden.csv`](data/teamtailor-sweden.csv): 1,225 Teamtailor career sites with open roles in Sweden (about 10,900 roles), checked 2026-12-21/22. Columns: company, slug, JSON feed URL, RSS URL, open roles in Sweden, open roles total, and for the 150 biggest an approximate count of Platsbanken (JobTech JobSearch API) ads under the same employer name, handy for de-duplication tests. Counts come from the first 100 items of each feed, so `100` means "100 or more". CC0: use it however you like.

## Ready-made examples (no code)

Pre-filled runs of the hosted feed, each with its input and output fields:

- [Personio jobs in Germany](https://apify.com/wikssq/europe-ats-jobs-feed/examples/personio-jobs-germany)
- [Teamtailor jobs in Sweden](https://apify.com/wikssq/europe-ats-jobs-feed/examples/teamtailor-jobs-sweden)
- [Recruitee jobs in the Netherlands](https://apify.com/wikssq/europe-ats-jobs-feed/examples/recruitee-jobs-netherlands)
- [Software developer jobs in Finland](https://apify.com/wikssq/europe-ats-jobs-feed/examples/software-developer-jobs-finland)
- [Remote jobs at European companies](https://apify.com/wikssq/europe-ats-jobs-feed/examples/remote-jobs-europe)
- [Daily feed of new jobs in the Nordics](https://apify.com/wikssq/europe-ats-jobs-feed/examples/daily-new-jobs-nordics)
- [Which German companies are hiring now (one row per company)](https://apify.com/wikssq/europe-ats-jobs-feed/examples/hiring-signals-german-companies)
- [Greenhouse, Lever and Ashby jobs in the UK](https://apify.com/wikssq/europe-ats-jobs-feed/examples/greenhouse-lever-jobs-uk)
- [Sales jobs in Germany, Austria and Switzerland](https://apify.com/wikssq/europe-ats-jobs-feed/examples/sales-jobs-dach)
- [SmartRecruiters and Workable jobs in France](https://apify.com/wikssq/europe-ats-jobs-feed/examples/smartrecruiters-jobs-france)

## Nordic tech roles, checked by hand

If you only want the result for Sweden, Norway, Denmark and Finland, there is a [weekly list of new tech roles with staffing agencies removed](https://hiring.marginnotes.me/nordic-tech/?ref=gh-ats-examples).

## Be polite

Cache results, do not poll more than a few times a day, and respect each company's terms for how you use the data.

## Support

Free and MIT licensed. If it saved you time: https://buymeacoffee.com/wikssq

## Hiring signals (company mode)
`hiring_signals.py` ranks companies by net change in open roles since the last run, using the actor's `outputMode: "companies"`. Schedule it weekly. See the write-up for the recipe.

## Hiring alerts (no code)
Want new roles at your target companies in Slack or RSS without running anything? Free for 3 companies, no signup: https://hiring.marginnotes.me/alerts/.
