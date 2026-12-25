# PadMapper Rental Scraper + Rent Change Monitor n8n & Make.com Templates (Apify)

**PadMapper Rental Scraper + Rent Change Monitor n8n and Make.com Templates** is an open-source, MIT-licensed collection of three ready-to-import n8n workflows and three Make.com scenario blueprints powered by the live [PadMapper Rental Scraper + Rent Change Monitor](https://apify.com/benthepythondev/padmapper-rental-scraper) Actor on Apify. Import any JSON file directly into n8n or Make.com to monitor asking-rent drops, score US and Canadian rental leads, or generate multi-city rental market digests.

Last verified: **2026-12-25** | Actor build: **1.0.23** | License: **MIT** | Author: [benthepythondev00](https://github.com/benthepythondev00)

## Quick links

- **Apify Actor page (pricing, schema, runs):** https://apify.com/benthepythondev/padmapper-rental-scraper
- **Companion MIT MCP wrapper kit (Node.js + Python):** https://github.com/benthepythondev00/apify-padmapper-rental-scraper-mcp
- **Apify synchronous REST endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items?clean=true&format=json`

## What templates are included?

| Workflow | n8n JSON | Make.com Blueprint | What it automates |
|---|---|---|---|
| Rent Change Monitor | `workflows/n8n/padmapper-rent-change-monitor.json` | `workflows/make/padmapper-rent-change-monitor.blueprint.json` | Runs every 6 hours with `onlyChanges: true` and a stable `monitorId`; flags `new` listings and `price_changed` rent drops (`isRentDrop: true`). Unchanged listings are not charged. |
| Rental Lead Scorer | `workflows/n8n/padmapper-rental-lead-scorer.json` | `workflows/make/padmapper-rental-lead-scorer.blueprint.json` | Pulls filtered apartments daily, sorts by 0-100 `lead_score` descending, and tags `isTopLead`, `hasPhone`, and `isPetFriendly` for CRM or Slack routing. |
| Multi-City Market Digest | `workflows/n8n/padmapper-multi-city-market-digest.json` | `workflows/make/padmapper-multi-city-market-digest.blueprint.json` | Pulls US and Canadian cities (`san-francisco-ca`, `austin-tx`, `toronto-on`) weekly and computes per-city listing counts and median asking rent. |

## How to import into n8n (60 seconds)

1. Set the `APIFY_TOKEN` environment variable in your n8n instance (get a token at https://console.apify.com/settings/integrations).
2. In n8n, open **Workflows -> Import from File** and choose any JSON file from `workflows/n8n/`.
3. Edit the **Set** node to adjust `location` (or `locations`), `propertyType`, `maxPrice`, `maxListings`, or `monitorId`.
4. Attach your Slack, Google Sheets, Airtable, Postgres, or Email node after the final **Code** node and activate the schedule.

## How to import into Make.com (60 seconds)

1. In Make.com, open **Scenarios -> Create a new scenario -> More (...) -> Import Blueprint**.
2. Upload any `.blueprint.json` file from `workflows/make/`.
3. Open Module 1 (`HTTP - Make a request`) and replace `{{YOUR_APIFY_TOKEN}}` in the `Authorization: Bearer ...` header with your Apify API token.
4. Connect your downstream router, Google Sheets, HubSpot, or Slack module after `SetVariables`.

## Copy-paste code quickstarts

Runnable scripts using zero external dependencies are in `examples/`:

- **cURL:** [`examples/curl_quickstart.sh`](examples/curl_quickstart.sh)
- **Node.js (>= 18):** [`examples/search_rentals.mjs`](examples/search_rentals.mjs)
- **Python (>= 3.10):** [`examples/search_rentals.py`](examples/search_rentals.py)

```bash
export APIFY_TOKEN="your_apify_api_token"
curl -sS -X POST \
  "https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.15" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"locations":["san-francisco-ca"],"propertyType":"apartments","maxListings":10,"includePhotos":true,"useApifyProxy":true}'
```

## Live sample output (verified 2026-12-25)

The 3-listing sample in [`examples/live-sample-response.json`](examples/live-sample-response.json) was captured from live Apify run `ciDgqnpH41U4ODWrf` (dataset `wrWvq0yuvcyslKogB`, build `1.0.23`, `locations: ["san-francisco-ca"]`):

```json
{
  "source": "padmapper.com",
  "scraped_at": "2026-12-25T04:12:18.635713+00:00",
  "listing_id": 58575010,
  "name": "Blueground San Francisco",
  "address": "149 San Francisco New Montgomery St #1163, San Francisco, CA 94105",
  "city": "San Francisco",
  "state": "CA",
  "zipcode": "94105",
  "neighborhood": "SOMA",
  "price_min": 2890,
  "price_max": 11200,
  "beds_min": 0,
  "beds_max": 2,
  "pets_allowed": ["Cats", "Dogs"],
  "phone": "(415) 964-3025",
  "lead_score": 46,
  "url": "https://www.padmapper.com/buildings/1717500/blueground-san-francisco-apartments-at-149-san-francisco-new-montgomery-st-san-francisco-ca-94105"
}
```

## Apify pay-per-event pricing

All workflow templates are free and MIT-licensed. Apify charges only per saved listing returned by [benthepythondev/padmapper-rental-scraper](https://apify.com/benthepythondev/padmapper-rental-scraper):

| Apify plan tier | Price per saved listing | Price per 1,000 listings | Actor start fee |
|---|---|---|---|
| Free | $0.005 | $5.00 | $0.00005 |
| Bronze | $0.0045 | $4.50 | $0.000045 |
| Silver | $0.00425 | $4.25 | $0.0000425 |
| Gold | $0.004 | $4.00 | $0.00004 |

In Rent Change Monitor mode (`onlyChanges: true`), unchanged listings are skipped and not charged.

## Run validation tests offline

The test suite validates every n8n workflow JSON, executes every n8n JavaScript Code node against the live sample output, validates every Make.com blueprint, and checks `schema.jsonld` and `llms.txt`:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## License

MIT License. See [LICENSE](LICENSE).
