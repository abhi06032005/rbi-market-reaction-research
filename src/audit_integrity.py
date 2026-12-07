"""Verify integrity and freeze invariants of the audited RBI event dataset."""

from __future__ import annotations

import csv
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"

VALID_AUDIT_STATUSES = frozenset(
    {
        "verified_pre_median",
        "verified_pre_other",
        "retrospective_only",
        "unverified",
        "missing",
    }
)


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_audit_and_manifests(verify_raw_hashes: bool = True) -> dict[str, Any]:
    """Validate all audited datasets, invariants, and index manifests.

    Args:
        verify_raw_hashes: When True, verify SHA-256 checksums of local raw index files
            if `data/raw_indices` is present.

    Returns:
        Summary dictionary of audited row counts and index integrity metrics.
    """
    raw_main = _read_csv(DATA_DIR / "rbi_rate_expectations_2016_2026.csv")
    raw_alt = _read_csv(DATA_DIR / "rbi_alternative_expectations.csv")
    audited = _read_csv(DATA_DIR / "audited_events.csv")
    source_audit = _read_csv(DATA_DIR / "event_source_audit.csv")
    exclusions = _read_csv(DATA_DIR / "exclusions.csv")
    bulletin_ois = _read_csv(DATA_DIR / "rbi_bulletin_2023_ois.csv")

    if len(raw_main) != 67:
        raise ValueError(f"Expected 67 rows in rbi_rate_expectations_2016_2026.csv, got {len(raw_main)}")
    if len(raw_alt) != 3:
        raise ValueError(f"Expected 3 rows in rbi_alternative_expectations.csv, got {len(raw_alt)}")
    if len(audited) != 67 or len(source_audit) != 67:
        raise ValueError("audited_events.csv and event_source_audit.csv must each have 67 rows")
    if len(bulletin_ois) != 41:
        raise ValueError(f"Expected 41 rows in rbi_bulletin_2023_ois.csv, got {len(bulletin_ois)}")

    audited_by_date = {r["announcement_date"]: r for r in audited}
    source_by_date = {r["announcement_date"]: r for r in source_audit}
    alt_by_date = {r["announcement_date"]: r for r in raw_alt}
    bulletin_by_date = {r["announcement_date"]: r for r in bulletin_ois}

    if len(audited_by_date) != 67 or set(audited_by_date) != {r["announcement_date"] for r in raw_main}:
        raise ValueError("Date mismatch between raw main CSV and audited_events.csv")

    for r in raw_main:
        d = r["announcement_date"]
        au = audited_by_date[d]
        sa = source_by_date[d]

        prev_p = Decimal(r["previous_repo_pct"])
        act_p = Decimal(r["actual_repo_pct"])
        exp_p = Decimal(r["expected_repo_pct"]) if r["expected_repo_pct"] else None

        act_bps = (act_p - prev_p) * Decimal("100")
        if act_bps != Decimal(au["actual_change_bps"]):
            raise ValueError(f"{d}: actual_change_bps mismatch ({act_bps} vs {au['actual_change_bps']})")

        if exp_p is not None:
            exp_bps = (exp_p - prev_p) * Decimal("100")
            surp_bps = (act_p - exp_p) * Decimal("100")
            if exp_bps != Decimal(au["expected_change_bps"]) or surp_bps != Decimal(au["surprise_bps"]):
                raise ValueError(f"{d}: expected/surprise bps mismatch")
        elif au["surprise_bps"] != "":
            raise ValueError(f"{d}: missing expected rate should yield blank surprise_bps")

        status = sa["audit_status"]
        if status not in VALID_AUDIT_STATUSES or status != au["audit_status"]:
            raise ValueError(f"{d}: invalid or mismatched audit_status {status}")

        if status.startswith("verified_pre"):
            pub = sa["poll_publication_datetime_ist"]
            ann = f"{d}T{sa['announcement_time_ist']}:00+05:30"
            if not pub:
                raise ValueError(f"{d}: verified_pre_* row missing publication timestamp")
            # Compare ISO date or full ISO datetime against announcement timestamp
            pub_cmp = f"{pub}T00:00:00+05:30" if len(pub) == 10 else pub
            if pub_cmp >= ann:
                raise ValueError(f"{d}: publication timestamp {pub} is not strictly before {ann}")

        if d in alt_by_date:
            alt_exp = Decimal(alt_by_date[d]["alternative_expected_repo_pct"])
            if Decimal(au["alt_expected_repo_pct"]) != alt_exp:
                raise ValueError(f"{d}: alt expectation mismatch")
            if Decimal(au["alt_surprise_bps"]) != (act_p - alt_exp) * Decimal("100"):
                raise ValueError(f"{d}: alt surprise_bps mismatch")

        # Validate RBI Bulletin Nov 2023 (Id=22190) OIS consistency and overlap with Box III.2
        if d in bulletin_by_date:
            bo = bulletin_by_date[d]
            if Decimal(bo["delta_policy_rate_bps"]) != act_bps:
                raise ValueError(f"{d}: bulletin delta_policy_rate_bps mismatch")
            er_val = Decimal(bo["bulletin_ois_excess_return_bps"])
            surp_val = Decimal(bo["bulletin_ois_implied_surprise_bps"])
            if surp_val != -er_val:
                raise ValueError(f"{d}: bulletin OIS surprise != -excess_return")
            if Decimal(au["rbi_bulletin_ois_excess_return_bps"]) != er_val:
                raise ValueError(f"{d}: audited_events bulletin excess return mismatch")
            if Decimal(au["rbi_bulletin_ois_implied_surprise_bps"]) != surp_val:
                raise ValueError(f"{d}: audited_events bulletin implied surprise mismatch")
            if au["rbi_ois_excess_return_bps"]:
                if Decimal(au["rbi_ois_excess_return_bps"]) != er_val:
                    raise ValueError(f"{d}: Box III.2 overlap excess return mismatch with Bulletin 22190")
        elif au["rbi_bulletin_ois_excess_return_bps"] or au["rbi_bulletin_ois_implied_surprise_bps"]:
            raise ValueError(f"{d}: unexpected bulletin OIS value outside Bulletin 22190 range")

    # Enforce latest credible pre-announcement poll median precedence for alternative rows
    if source_by_date["2022-06-08"]["poll_publication_datetime_ist"][:10] <= "2022-05-16":
        raise ValueError("2022-06-08 primary poll must be strictly later than May 16 Reuters poll")
    if source_by_date["2024-12-06"]["poll_publication_datetime_ist"][:10] <= "2024-10-30":
        raise ValueError("2024-12-06 primary poll must be strictly later than Oct 30 Reuters poll")
    if Decimal(audited_by_date["2022-08-05"]["expected_repo_pct"]) != Decimal("5.25"):
        raise ValueError("2022-08-05 primary forecast must be derived poll median (5.25%)")

    manifest_path = DATA_DIR / "index_manifest.json"
    manifest_csv_path = DATA_DIR / "index_manifest.csv"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest_csv_rows = _read_csv(manifest_csv_path)
    if len(manifest) != 18 or len(manifest_csv_rows) != 18:
        raise ValueError("index_manifest.json and index_manifest.csv must each contain 18 series")
    csv_manifest_map = {(r["slug"], r["series_type"]): r for r in manifest_csv_rows}
    for entry in manifest:
        c_entry = csv_manifest_map.get((entry["slug"], entry["series_type"]))
        if not c_entry or c_entry["sha256"] != entry["sha256"] or c_entry["end_date"] != entry["end_date"]:
            raise ValueError(f"Manifest JSON/CSV mismatch for {entry['slug']} {entry['series_type']}")
        if entry["start_date"] != "2015-07-01" or entry["end_date"] != "2026-12-04" or int(entry["row_count"]) != 2832:
            raise ValueError(f"Unexpected index coverage in manifest for {entry['slug']} {entry['series_type']}")

    raw_dir = DATA_DIR / "raw_indices"
    raw_checked = 0
    if verify_raw_hashes and raw_dir.exists():
        for entry in manifest:
            p = REPO_ROOT / entry["local_rel_path"]
            if not p.exists():
                raise FileNotFoundError(f"Missing local raw index file: {p}")
            digest = _sha256_file(p)
            if digest != entry["sha256"]:
                raise ValueError(f"SHA-256 mismatch for {entry['local_rel_path']}")
            raw_checked += 1

    bulletin_major_dates = {
        r["announcement_date"]
        for r in bulletin_ois
        if r["regime"] == "MPC" and abs(Decimal(r["bulletin_ois_excess_return_bps"])) >= Decimal("15")
    }
    expected_major_dates = {"2018-10-05", "2020-03-27", "2022-02-10", "2022-05-04", "2022-09-30"}
    if bulletin_major_dates != expected_major_dates:
        raise ValueError(f"Unexpected RBI Bulletin major OIS surprise dates: {sorted(bulletin_major_dates)}")

    strict_rows = [r for r in audited if r["strict_pre_median_mpc"] == "true"]
    strict_tight = sum(1 for r in strict_rows if Decimal(r["surprise_bps"]) > 0)
    strict_ease = sum(1 for r in strict_rows if Decimal(r["surprise_bps"]) < 0)
    strict_exp = [r for r in strict_rows if Decimal(r["surprise_bps"]) == 0]
    strict_exp_holds = sum(1 for r in strict_exp if Decimal(r["actual_change_bps"]) == 0)
    strict_exp_changes = sum(1 for r in strict_exp if Decimal(r["actual_change_bps"]) != 0)
    strict_mc_unquantified = sum(
        1
        for r in strict_rows
        if source_by_date[r["announcement_date"]]["poll_statistic_type"] == "mc_consensus_unverified_count"
    )
    strict_explicit_medians = sum(
        1
        for r in strict_rows
        if "median" in source_by_date[r["announcement_date"]]["poll_statistic_type"]
    )
    strict_verified_median_maj = len(strict_rows) - strict_mc_unquantified
    strict_majority_or_unanimous = strict_verified_median_maj - strict_explicit_medians

    return {
        "total_events": len(audited),
        "mpc_events": sum(1 for r in audited if r["regime"] == "MPC"),
        "strict_pre_median_mpc": len(strict_rows),
        "strict_verified_median_or_majority_mpc": strict_verified_median_maj,
        "strict_explicit_medians": strict_explicit_medians,
        "strict_majority_or_unanimous": strict_majority_or_unanimous,
        "strict_mc_unquantified_consensus": strict_mc_unquantified,
        "strict_surprises": strict_tight + strict_ease,
        "strict_tightening": strict_tight,
        "strict_easing": strict_ease,
        "strict_expected_total": len(strict_exp),
        "strict_expected_holds": strict_exp_holds,
        "strict_expected_changes": strict_exp_changes,
        "all_verified_pre_mpc": sum(1 for r in audited if r["all_verified_pre_mpc"] == "true"),
        "broad_documented_mpc": sum(1 for r in audited if r["broad_documented_mpc"] == "true"),
        "box_iii2_ois_events": sum(1 for r in audited if r["rbi_ois_implied_surprise_bps"] != ""),
        "bulletin_ois_all_events": sum(1 for r in audited if r["rbi_bulletin_ois_implied_surprise_bps"] != ""),
        "bulletin_ois_mpc_events": sum(
            1 for r in audited if r["regime"] == "MPC" and r["rbi_bulletin_ois_implied_surprise_bps"] != ""
        ),
        "bulletin_ois_mpc_scheduled_events": sum(
            1
            for r in audited
            if r["regime"] == "MPC" and r["is_scheduled"] == "true" and r["rbi_bulletin_ois_implied_surprise_bps"] != ""
        ),
        "bulletin_ois_mpc_major_surprises": len(bulletin_major_dates),
        "exclusions_rows": len(exclusions),
        "manifest_series": len(manifest),
        "raw_files_sha_verified": raw_checked,
    }


def main() -> None:
    summary = verify_audit_and_manifests(verify_raw_hashes=True)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
