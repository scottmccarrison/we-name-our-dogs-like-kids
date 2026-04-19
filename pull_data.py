import requests
import csv
import json
import os

# All resource IDs by year
resources = {
    2007: "2623112a-bc79-4318-b816-ebb1d576da9c",
    2008: "82040517-c2c1-41d9-a810-73b15603cd9a",
    2009: "5a019e45-e2cb-4f48-8934-1988923239d2",
    2010: "174fc1be-68a6-4b6a-96d9-e5ef540b8e95",
    2011: "a0b2bd41-cee9-4501-92b9-4cd55ed61ee6",
    2012: "891ee2e8-411a-433c-80a3-885b13008d66",
    2013: "9ad226b2-4231-4158-bf71-043be226e3d9",
    2014: "19e5756c-a964-4ac3-abb5-ab1f7a1f9bd6",
    2015: "4d49202b-8bac-4cf9-9915-798a342253a6",
    2016: "c88d57d4-cb43-4257-a3f1-ca46f0c837de",
    2017: "ca0c8ba9-205c-4f5f-a1be-b87245046ad0",
    2018: "53211313-01c9-46e2-b520-a5748a10fd7c",
    2019: "37b11f07-361f-442a-966e-fbdc5eef0840",
    2020: "75e867fe-3154-4be8-a7f3-5909653e5c06",
    2021: "e16d4ab3-842a-4f39-9ad7-ce5921002280",
    2022: "08601304-be82-44f7-95af-2ddc1f556343",
    2023: "2efe9402-3372-4757-a123-9c32ff65391f",
    2024: "ecedb5a4-4e9d-469b-8cde-2673ee48c482",
    2025: "2491c511-6541-42a7-9e0a-0e090c06dfe8",
    2026: "bbc3d2bc-1021-476e-ae79-297c2d3c1496",
}

BASE = "https://data.wprdc.org/api/3/action/datastore_search"
all_rows = []

for year, rid in sorted(resources.items()):
    offset = 0
    year_count = 0
    while True:
        url = f"{BASE}?resource_id={rid}&limit=10000&offset={offset}"
        resp = requests.get(url)
        data = resp.json()
        if not data["success"]:
            print(f"  ERROR for {year}: {data}")
            break
        records = data["result"]["records"]
        if not records:
            break
        for r in records:
            r["Year"] = year
        all_rows.extend(records)
        year_count += len(records)
        offset += len(records)
    print(f"  {year}: {year_count} rows")

print(f"\nTotal: {len(all_rows)} rows")

# Save as CSV
outpath = os.path.expanduser("~/data-viz-project/dog_licenses_all.csv")
if all_rows:
    keys = ["Year", "LicenseType", "Breed", "Color", "DogName", "OwnerZip", "ExpYear", "ValidDate"]
    with open(outpath, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(all_rows)
    print(f"Saved to {outpath}")
