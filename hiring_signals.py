"""Weekly "who is scaling hiring" report from the Europe ATS Jobs Feed (company mode).

pip install apify-client
APIFY_TOKEN=... python hiring_signals.py DE     # country code, default DE

Run it on a weekly schedule. The first run only records a baseline (firstCheck=true);
from the second run on, every company row carries newRoles / closedRoles / netChange
since the previous run, so the ranking below becomes meaningful.
Actor: https://apify.com/wikssq/europe-ats-jobs-feed  ($0.005 per company row)
"""
import os, sys
from apify_client import ApifyClient

country = sys.argv[1] if len(sys.argv) > 1 else "DE"
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("wikssq/europe-ats-jobs-feed").call(run_input={
    "outputMode": "companies",
    "countries": [country],
    "maxCompanies": 200,          # hard cost cap: 200 x $0.005 = $1.00
})
rows = client.dataset(run["defaultDatasetId"]).list_items().items
rows = [r for r in rows if r.get("recordType", "company") == "company"]

if rows and all(r.get("firstCheck") for r in rows):
    print("Baseline saved. Run again next week to see deltas.")
    rows.sort(key=lambda r: -r["openRoles"])
else:
    rows = [r for r in rows if r.get("netChange") is not None]
    rows.sort(key=lambda r: -(r["netChange"] or 0))

print(f"{'company':32} {'open':>5} {'new':>4} {'closed':>6} {'net':>4}  top departments")
for r in rows[:25]:
    deps = ", ".join(d["name"] for d in r["topDepartments"][:3])
    print(f"{r['company'][:32]:32} {r['openRoles']:5} {str(r['newRoles'] or '-'):>4} "
          f"{str(r['closedRoles'] or '-'):>6} {str(r['netChange'] or '-'):>4}  {deps}")

frozen = [r["company"] for r in rows if r.get("openRoles") == 0]
if frozen:
    print("\nHiring freeze (board went to zero):", ", ".join(frozen))
