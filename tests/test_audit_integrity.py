"""Data audit and manifest integrity tests."""

from __future__ import annotations

import csv
from pathlib import Path

from src.audit_integrity import DATA_DIR, verify_audit_and_manifests


def test_audit_invariants_and_manifest_pass() -> None:
    summary = verify_audit_and_manifests(verify_raw_hashes=True)
    assert summary["total_events"] == 67
    assert summary["mpc_events"] == 63
    assert summary["strict_pre_median_mpc"] == 40
    assert summary["strict_surprises"] == 14
    assert summary["manifest_series"] == 18


def test_missing_unscheduled_excluded_from_survey_samples() -> None:
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        rows = {r["announcement_date"]: r for r in csv.DictReader(f)}

    for d in ("2020-05-22", "2022-05-04"):
        r = rows[d]
        assert r["audit_status"] == "missing"
        assert r["surprise_bps"] == ""
        assert r["strict_pre_median_mpc"] == "false"
        assert r["all_verified_pre_mpc"] == "false"
        assert r["broad_documented_mpc"] == "false"
        assert r["rbi_ois_implied_surprise_bps"] != ""


def test_known_surprise_signs_and_alt_expectations() -> None:
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        rows = {r["announcement_date"]: r for r in csv.DictReader(f)}

    assert rows["2016-10-04"]["surprise_bps"] == "-25"
    assert rows["2016-12-07"]["surprise_bps"] == "25"
    assert rows["2022-08-05"]["surprise_bps"] == "15"
    assert rows["2022-08-05"]["alt_surprise_bps"] == "0"
    assert rows["2025-06-06"]["surprise_bps"] == "-25"
    assert rows["2026-12-04"]["surprise_bps"] == "25"
    assert rows["2026-12-04"]["right_censored_post_windows"] == "true"


def test_expected_decisions_include_rate_changes() -> None:
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    expected = [r for r in rows if r["strict_pre_median_mpc"] == "true" and r["surprise_bps"] == "0"]
    assert len(expected) == 26
    holds = [r for r in expected if r["actual_change_bps"] == "0"]
    changes = [r for r in expected if r["actual_change_bps"] != "0"]
    assert len(holds) == 19
    assert len(changes) == 7


def test_verified_pre_median_quotes_support_rate_and_poll() -> None:
    with (DATA_DIR / "event_source_audit.csv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for r in rows:
        if r["audit_status"] != "verified_pre_median":
            continue
        q = r["verbatim_quote"]
        exp = r["expected_repo_pct"]
        chg = r["expected_change_bps"]
        has_rate = (
            (exp in q)
            or (exp.rstrip("0").rstrip(".") in q)
            or (
                str(abs(int(float(chg)))) in q
                if chg != "0"
                else any(w in q.lower() for w in ("hold", "unchanged", "steady", "status quo", "leave", "pause", "maintain"))
            )
        )
        has_poll = any(
            w in q.lower()
            for w in ("poll", "survey", "reuters", "moneycontrol", "economists", "analysts", "forecasters", "participants", "respondents")
        )
        assert has_rate and has_poll, f"{r['announcement_date']} quote missing rate or poll support: {q}"
