"""Download and validate official NSE sector index daily Price and TRI series.

Sources:
- Official Nifty Indices historical endpoints:
  - Price Return Index (PRI): https://www.niftyindices.com/BackPage/getHistoricaldatatabletoString
  - Total Return Index (TRI): https://www.niftyindices.com/BackPage/getTotalReturnIndexString
- Optional Yahoo Finance cross-check (yfinance) for verification only.

Raw downloaded index CSVs are stored under data/raw_indices/ (gitignored per
niftyindices.com redistribution restrictions), while manifests, metadata, and
SHA-256 hashes are written to data/index_manifest.csv and data/index_manifest.json.
"""

from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import requests

REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = REPO_ROOT / "data" / "raw_indices"
MANIFEST_JSON = REPO_ROOT / "data" / "index_manifest.json"
MANIFEST_CSV = REPO_ROOT / "data" / "index_manifest.csv"

PRI_URL = "https://www.niftyindices.com/BackPage/getHistoricaldatatabletoString"
TRI_URL = "https://www.niftyindices.com/BackPage/getTotalReturnIndexString"

INDICES: list[dict[str, str]] = [
    {"slug": "nifty_50", "index_name": "Nifty 50", "yf_ticker": "^NSEI", "role": "primary_market"},
    {"slug": "nifty_bank", "index_name": "Nifty Bank", "yf_ticker": "^NSEBANK", "role": "sector"},
    {"slug": "nifty_it", "index_name": "Nifty IT", "yf_ticker": "^CNXIT", "role": "sector"},
    {"slug": "nifty_auto", "index_name": "Nifty Auto", "yf_ticker": "^CNXAUTO", "role": "sector"},
    {"slug": "nifty_pharma", "index_name": "Nifty Pharma", "yf_ticker": "^CNXPHARMA", "role": "sector"},
    {"slug": "nifty_realty", "index_name": "Nifty Realty", "yf_ticker": "^CNXREALTY", "role": "sector"},
    {"slug": "nifty_fmcg", "index_name": "Nifty FMCG", "yf_ticker": "^CNXFMCG", "role": "sector"},
    {"slug": "nifty_metal", "index_name": "Nifty Metal", "yf_ticker": "^CNXMETAL", "role": "sector"},
    {"slug": "nifty_psu_bank", "index_name": "Nifty PSU Bank", "yf_ticker": "^CNXPSUBANK", "role": "sector_optional"},
]

DATE_CHUNKS: list[tuple[str, str]] = [
    ("01-Jul-2015", "30-Jun-2016"),
    ("01-Jul-2016", "30-Jun-2017"),
    ("01-Jul-2017", "30-Jun-2018"),
    ("01-Jul-2018", "30-Jun-2019"),
    ("01-Jul-2019", "30-Jun-2020"),
    ("01-Jul-2020", "30-Jun-2021"),
    ("01-Jul-2021", "30-Jun-2022"),
    ("01-Jul-2022", "30-Jun-2023"),
    ("01-Jul-2023", "30-Jun-2024"),
    ("01-Jul-2024", "30-Jun-2025"),
    ("01-Jul-2025", "30-Jun-2026"),
    ("01-Jul-2026", "04-Dec-2026"),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    "Content-Type": "application/json; charset=UTF-8",
    "Origin": "https://www.niftyindices.com",
    "Referer": "https://www.niftyindices.com/reports/historical-data",
    "X-Requested-With": "XMLHttpRequest",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _parse_nifty_d_payload(resp_json: Any) -> list[dict[str, Any]]:
    if isinstance(resp_json, list):
        return resp_json
    if isinstance(resp_json, str):
        parsed = json.loads(resp_json)
        return _parse_nifty_d_payload(parsed)
    if isinstance(resp_json, dict):
        raw = resp_json.get("d", "")
        if not raw:
            return []
        return _parse_nifty_d_payload(raw)
    return []


def fetch_chunk(
    session: requests.Session,
    endpoint: str,
    index_name: str,
    start_str: str,
    end_str: str,
    retries: int = 3,
) -> list[dict[str, Any]]:
    payload = {
        "cinfo": f"{{'name':'{index_name}','startDate':'{start_str}','endDate':'{end_str}','indexName':'{index_name}'}}"
    }
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            r = session.post(endpoint, headers=HEADERS, json=payload, timeout=30)
            r.raise_for_status()
            return _parse_nifty_d_payload(r.json())
        except Exception as exc:
            last_err = exc
            time.sleep(1.0 + attempt)
    raise RuntimeError(f"Failed fetching {index_name} [{start_str}..{end_str}] from {endpoint}: {last_err}")


def fetch_price_series(session: requests.Session, index_name: str) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for s_dt, e_dt in DATE_CHUNKS:
        rows.extend(fetch_chunk(session, PRI_URL, index_name, s_dt, e_dt))
        time.sleep(0.15)
    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError(f"No Price data returned for {index_name}")
    df["date"] = pd.to_datetime(df["HistoricalDate"], format="%d %b %Y").dt.strftime("%Y-%m-%d")
    for col, out_col in [("OPEN", "open"), ("HIGH", "high"), ("LOW", "low"), ("CLOSE", "close")]:
        df[out_col] = pd.to_numeric(df[col], errors="coerce")
    df = df[["date", "INDEX_NAME", "open", "high", "low", "close"]].rename(columns={"INDEX_NAME": "index_name"})
    df = df.dropna(subset=["date", "close"]).drop_duplicates(subset=["date"]).sort_values("date").reset_index(drop=True)
    return df


def fetch_tri_series(session: requests.Session, index_name: str) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for s_dt, e_dt in DATE_CHUNKS:
        rows.extend(fetch_chunk(session, TRI_URL, index_name, s_dt, e_dt))
        time.sleep(0.15)
    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError(f"No TRI data returned for {index_name}")
    df["date"] = pd.to_datetime(df["Date"], format="%d %b %Y").dt.strftime("%Y-%m-%d")
    df["tri_close"] = pd.to_numeric(df["TotalReturnsIndex"], errors="coerce")
    df = df[["date", "Index Name", "tri_close"]].rename(columns={"Index Name": "index_name"})
    df = df.dropna(subset=["date", "tri_close"]).drop_duplicates(subset=["date"]).sort_values("date").reset_index(drop=True)
    return df


def main(update_manifest: bool = False) -> None:
    """Download NSE PRI/TRI CSVs and preserve original SHA-256 manifests unless update_manifest=True."""
    import argparse

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    retrieved_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest_rows: list[dict[str, Any]] = []

    has_existing_manifest = MANIFEST_JSON.exists() and MANIFEST_CSV.exists()
    existing_hashes: dict[tuple[str, str], dict[str, Any]] = {}
    if has_existing_manifest:
        for entry in json.loads(MANIFEST_JSON.read_text(encoding="utf-8")):
            existing_hashes[(entry["slug"], entry["series_type"])] = entry

    session = requests.Session()
    # Warm cookie/session on main page
    session.get("https://www.niftyindices.com/reports/historical-data", headers={"User-Agent": HEADERS["User-Agent"]}, timeout=20)

    nifty50_dates: set[str] | None = None

    for meta in INDICES:
        slug = meta["slug"]
        idx_name = meta["index_name"]
        print(f"Downloading {idx_name} (PRI + TRI)...", flush=True)

        df_pri = fetch_price_series(session, idx_name)
        pri_path = RAW_DIR / f"{slug}_pri.csv"
        df_pri.to_csv(pri_path, index=False)

        df_tri = fetch_tri_series(session, idx_name)
        tri_path = RAW_DIR / f"{slug}_tri.csv"
        df_tri.to_csv(tri_path, index=False)

        if slug == "nifty_50":
            nifty50_dates = set(df_pri["date"])

        for series_type, df_s, out_path, src_url in [
            ("PRI", df_pri, pri_path, PRI_URL),
            ("TRI", df_tri, tri_path, TRI_URL),
        ]:
            dates_set = set(df_s["date"])
            missing_vs_n50 = sorted(nifty50_dates - dates_set) if nifty50_dates is not None else []
            extra_vs_n50 = sorted(dates_set - nifty50_dates) if nifty50_dates is not None else []
            digest = sha256_file(out_path)
            manifest_rows.append(
                {
                    "slug": slug,
                    "index_name": idx_name,
                    "role": meta["role"],
                    "series_type": series_type,
                    "units": "index_points",
                    "timezone": "Asia/Kolkata (NSE EOD close 15:30 IST)",
                    "start_date": df_s["date"].iloc[0],
                    "end_date": df_s["date"].iloc[-1],
                    "row_count": int(len(df_s)),
                    "missing_vs_nifty50_count": len(missing_vs_n50),
                    "missing_vs_nifty50_dates": ";".join(missing_vs_n50),
                    "extra_vs_nifty50_count": len(extra_vs_n50),
                    "sha256": digest,
                    "local_rel_path": str(out_path.relative_to(REPO_ROOT)).replace("\\", "/"),
                    "source_url": src_url,
                    "source_portal": "https://www.niftyindices.com/reports/historical-data",
                    "yf_reference_ticker": meta["yf_ticker"],
                    "retrieved_utc": retrieved_at,
                    "redistribution_note": "Raw index series excluded from git per niftyindices.com Terms of Use; regenerate via src/download_indices.py",
                }
            )
            status_note = ""
            if has_existing_manifest and not update_manifest:
                orig = existing_hashes.get((slug, series_type))
                if not orig or orig["sha256"] != digest:
                    raise ValueError(
                        f"Downloaded {slug} {series_type} SHA-256 ({digest[:12]}...) does not match preserved manifest "
                        f"({orig['sha256'][:12] if orig else 'missing'}...); original manifest left untouched."
                    )
                status_note = " [matches preserved SHA-256]"
            print(
                f"  {slug} {series_type}: {len(df_s)} rows ({df_s['date'].iloc[0]}..{df_s['date'].iloc[-1]}), "
                f"missing_vs_n50={len(missing_vs_n50)}, sha256={digest[:12]}...{status_note}",
                flush=True,
            )

    if update_manifest or not has_existing_manifest:
        MANIFEST_JSON.write_text(json.dumps(manifest_rows, indent=2), encoding="utf-8")
        pd.DataFrame(manifest_rows).to_csv(MANIFEST_CSV, index=False)
        print(f"Saved manifest: {MANIFEST_CSV} & {MANIFEST_JSON}", flush=True)
    else:
        print(f"Preserved original SHA-256 manifests: {MANIFEST_CSV} & {MANIFEST_JSON}", flush=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Download official NSE sector index PRI and TRI series.")
    parser.add_argument(
        "--update-manifest",
        action="store_true",
        help="Explicitly regenerate data/index_manifest.json and data/index_manifest.csv instead of verifying against preserved checksums.",
    )
    cli_args = parser.parse_args()
    main(update_manifest=cli_args.update_manifest)
