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

    if len(raw_main) != 67:
        raise ValueError(f"Expected 67 rows in rbi_rate_expectations_2016_2026.csv, got {len(raw_main)}")
    if len(raw_alt) != 3:
        raise ValueError(f"Expected 3 rows in rbi_alternative_expectations.csv, got {len(raw_alt)}")
    if len(audited) != 67 or len(source_audit) != 67:
        raise ValueError("audited_events.csv and event_source_audit.csv must each have 67 rows")

    audited_by_date = {r["announcement_date"]: r for r in audited}
    source_by_date = {r["announcement_date"]: r for r in source_audit}
    alt_by_date = {r["announcement_date"]: r for r in raw_alt}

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

    manifest_path = DATA_DIR / "index_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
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

    return {
        "total_events": len(audited),
        "mpc_events": sum(1 for r in audited if r["regime"] == "MPC"),
        "strict_pre_median_mpc": sum(1 for r in audited if r["strict_pre_median_mpc"] == "true"),
        "strict_surprises": sum(
            1 for r in audited if r["strict_pre_median_mpc"] == "true" and r["is_surprise_nonzero"] == "true"
        ),
        "all_verified_pre_mpc": sum(1 for r in audited if r["all_verified_pre_mpc"] == "true"),
        "broad_documented_mpc": sum(1 for r in audited if r["broad_documented_mpc"] == "true"),
        "exclusions_rows": len(exclusions),
        "manifest_series": len(manifest),
        "raw_files_sha_verified": raw_checked,
    }


def main() -> None:
    summary = verify_audit_and_manifests(verify_raw_hashes=True)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
