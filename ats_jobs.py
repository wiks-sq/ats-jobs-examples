#!/usr/bin/env python3
"""Pull every open job from a company career board on a public ATS API.
Usage: python3 ats_jobs.py greenhouse:wolt lever:palantir recruitee:bunq personio:personio ...
Prints one JSON object per line. Standard library only."""
import sys, json, urllib.request, xml.etree.ElementTree as ET

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ats-jobs-examples/1.0", "Accept": "application/json, */*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def greenhouse(slug):
    for j in json.loads(get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs"))["jobs"]:
        yield dict(title=j["title"], location=(j.get("location") or {}).get("name"), url=j["absolute_url"], posted=j.get("updated_at"))

def lever(slug):
    for j in json.loads(get(f"https://api.lever.co/v0/postings/{slug}?mode=json")):
        c = j.get("categories") or {}
        yield dict(title=j["text"], location=c.get("location"), url=j["hostedUrl"], posted=j.get("createdAt"))

def ashby(slug):
    for j in json.loads(get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}"))["jobs"]:
        yield dict(title=j["title"], location=j.get("location"), url=j["jobUrl"], posted=j.get("publishedAt"))

def recruitee(slug):
    for j in json.loads(get(f"https://{slug}.recruitee.com/api/offers/"))["offers"]:
        yield dict(title=j["title"], location=j.get("location"), url=j["careers_url"], posted=j.get("published_at"))

def personio(slug):
    root = ET.fromstring(get(f"https://{slug}.jobs.personio.de/xml"))
    for p in root.iter("position"):
        i = p.findtext("id")
        yield dict(title=p.findtext("name"), location=p.findtext("office"), url=f"https://{slug}.jobs.personio.de/job/{i}", posted=p.findtext("createdAt"))

def smartrecruiters(slug):
    for j in json.loads(get(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=100"))["content"]:
        l = j.get("location") or {}
        yield dict(title=j["name"], location=", ".join(x for x in (l.get("city"), l.get("country")) if x), url=f"https://jobs.smartrecruiters.com/{slug}/{j['id']}", posted=j.get("releasedDate"))

def teamtailor(slug):
    root = ET.fromstring(get(f"https://{slug}.teamtailor.com/jobs.rss"))
    for it in root.iter("item"):
        yield dict(title=it.findtext("title"), location=None, url=it.findtext("link"), posted=it.findtext("pubDate"))

ADAPTERS = dict(greenhouse=greenhouse, lever=lever, ashby=ashby, recruitee=recruitee, personio=personio, smartrecruiters=smartrecruiters, teamtailor=teamtailor)

if __name__ == "__main__":
    for spec in sys.argv[1:]:
        ats, _, slug = spec.partition(":")
        try:
            for job in ADAPTERS[ats](slug):
                print(json.dumps(dict(ats=ats, company=slug, **job), ensure_ascii=False))
        except Exception as e:
            print(f"# {spec}: {e}", file=sys.stderr)
