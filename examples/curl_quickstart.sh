#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

curl -sS -X POST \
  "https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.15" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "locations": ["san-francisco-ca"],
    "propertyType": "apartments",
    "maxListings": 10,
    "includePhotos": true,
    "useApifyProxy": true
  }'
