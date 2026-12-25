#!/usr/bin/env python3
"""Zero-dependency Python (>= 3.10) quickstart for PadMapper Rental Scraper + Rent Change Monitor on Apify."""
from __future__ import annotations

import json
import os
import sys
import urllib.request

ENDPOINT = (
    "https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/"
    "run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.15"
)


def main() -> int:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN from https://console.apify.com/settings/integrations", file=sys.stderr)
        return 1
    payload = {
        "locations": ["san-francisco-ca"],
        "propertyType": "apartments",
        "maxListings": 10,
        "includePhotos": True,
        "useApifyProxy": True,
    }
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        listings = json.loads(resp.read().decode("utf-8"))
    for row in listings:
        print(f"{row.get('name') or row.get('address')} | ${row.get('price_min')}-${row.get('price_max')} | score={row.get('lead_score')} | {row.get('url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
