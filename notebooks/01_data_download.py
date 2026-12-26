# ---
# jupyter:
#   jupytext:
#     formats: py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # 01 — Data download
#
# Marine occurrence records from [OBIS](https://obis.org) for the Celtic Sea, the
# Bristol Channel and the coasts around them: 11W to 4W, 48N to 53N, January to
# June 2020. Only the positions matter here. They are the "sample sites" whose cell
# assignment is tested when the grid scale changes.
#
# No credentials are needed. OBIS mints no DOI for a query, so the query, the
# retrieval date, the file's SHA-256 and every contributing dataset are logged to
# `data/raw/sources.json`. OBIS is a live database: a later run can return a
# slightly different set of records.

# %%
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

RAW_DIR = Path("../data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

API = "https://api.obis.org/v3"
WEST, SOUTH, EAST, NORTH = -11.0, 48.0, -4.0, 53.0
QUERY = {
    "geometry": (
        f"POLYGON(({WEST} {SOUTH},{EAST} {SOUTH},{EAST} {NORTH},"
        f"{WEST} {NORTH},{WEST} {SOUTH}))"
    ),
    "startdate": "2020-01-01",
    "enddate": "2020-06-30",
}
FIELDS = "id,dataset_id,decimalLongitude,decimalLatitude,coordinateUncertaintyInMeters"
PAGE = 5000


# %%
def get_json(session: requests.Session, path: str, params: dict | None = None) -> dict:
    """GET with a few retries on transient failures."""
    for attempt in range(4):
        try:
            response = session.get(f"{API}/{path}", params=params, timeout=120)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == 3:
                raise
            time.sleep(2**attempt)


def fetch_records(session: requests.Session) -> pd.DataFrame:
    """Page through the query with OBIS's cursor (`after` = last id seen)."""
    rows, after = [], None
    while True:
        params = {**QUERY, "size": PAGE, "fields": FIELDS}
        if after:
            params["after"] = after
        page = get_json(session, "occurrence", params)
        if not page["results"]:
            break
        rows.extend(page["results"])
        after = page["results"][-1]["id"]
        if len(rows) >= page["total"]:
            break
    assert len(rows) == page["total"], (len(rows), page["total"])
    return pd.DataFrame(rows)


# %%
with requests.Session() as session:
    records = fetch_records(session)
assert records["id"].is_unique

out = RAW_DIR / "obis_celtic_sea_2020h1.parquet"
records.to_parquet(out, index=False)
print(f"{len(records):,} records from {records['dataset_id'].nunique()} datasets")

# %% [markdown]
# ## Source log
#
# OBIS asks that each contributing dataset be cited, so their titles, citations and
# licence statements are kept alongside the query and in `results/obis_datasets.csv`.
# Where a dataset gives no citation, one is compiled from its listed creators, title
# and URL, and marked as compiled.


# %%
def compiled_citation(meta: dict) -> str:
    """Creators, title and URL, for a dataset that states no citation of its own."""
    names = []
    for contact in meta.get("contacts") or []:
        if contact.get("type") == "creator":
            person = " ".join(filter(None, (contact.get("givenname"), contact.get("surname"))))
            names.append((person or contact.get("organization") or "").strip())
    creators = "; ".join(dict.fromkeys(filter(None, names))) or "Creator not stated"
    return f"{creators}. {meta.get('title')}. {meta.get('url')}"


def dataset_entry(dataset_id: str) -> dict:
    with requests.Session() as session:
        found = get_json(session, f"dataset/{dataset_id}")["results"]
    meta = found[0] if found else {}
    stated = (meta.get("citation") or "").strip()
    return {
        "id": dataset_id,
        "title": meta.get("title"),
        "url": meta.get("url"),
        "citation": stated or compiled_citation(meta),
        "citation_source": "publisher" if stated else "compiled from OBIS metadata",
        "license": " ".join((meta.get("intellectualrights") or "not stated").split()),
    }


with ThreadPoolExecutor(4) as pool:
    datasets = list(pool.map(dataset_entry, sorted(records["dataset_id"].unique())))

source = {
    "name": "OBIS occurrence records, Celtic Sea, January to June 2020",
    "url": f"{API}/occurrence",
    "doi": None,
    "query": QUERY,
    "records": len(records),
    "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "file": out.name,
    "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
    "datasets": datasets,
}
(RAW_DIR / "sources.json").write_text(json.dumps({"sources": [source]}, indent=2))

table = pd.DataFrame(datasets)
table.insert(1, "records", table["id"].map(records["dataset_id"].value_counts()))
RESULTS = Path("../results")
RESULTS.mkdir(exist_ok=True)
table = table.sort_values("records", ascending=False)
table.to_csv(RESULTS / "obis_datasets.csv", index=False)
table[["title", "records", "citation_source", "license"]]
