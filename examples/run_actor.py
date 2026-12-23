"""Zero-dependency Python 3 example calling any Actor in the suite synchronously."""
import json
import os
import sys
import urllib.parse
import urllib.request

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set APIFY_TOKEN first: export APIFY_TOKEN=apify_api_xxxxx")

actor_id = os.environ.get("ACTOR_ID", "theo_12134~b2b-outbound-readiness-enricher")
payload = json.dumps({
    "domains": ["stripe.com", "linear.app", "notion.so"],
    "onlyHighIntent": False,
}).encode("utf-8")

url = (
    f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items"
    f"?token={urllib.parse.quote(token)}"
)
req = urllib.request.Request(
    url,
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(req, timeout=60) as resp:
    items = json.loads(resp.read().decode("utf-8"))

print(f"Received {len(items)} records:")
print(json.dumps(items[:2], indent=2))
