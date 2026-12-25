#!/usr/bin/env node
/**
 * Zero-dependency Node.js (>= 18) quickstart for PadMapper Rental Scraper + Rent Change Monitor on Apify.
 */
const token = (process.env.APIFY_TOKEN || "").trim();
if (!token) {
  console.error("Set APIFY_TOKEN from https://console.apify.com/settings/integrations");
  process.exit(1);
}

const endpoint =
  "https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.15";

const response = await fetch(endpoint, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${token}`,
    "Content-Type": "application/json",
    Accept: "application/json",
  },
  body: JSON.stringify({
    locations: ["san-francisco-ca"],
    propertyType: "apartments",
    maxListings: 10,
    includePhotos: true,
    useApifyProxy: true,
  }),
});

if (!response.ok) {
  throw new Error(`Apify API error HTTP ${response.status}: ${(await response.text()).slice(0, 300)}`);
}

const listings = await response.json();
for (const row of listings) {
  console.log(`${row.name || row.address} | $${row.price_min}-$${row.price_max} | score=${row.lead_score} | ${row.url}`);
}
