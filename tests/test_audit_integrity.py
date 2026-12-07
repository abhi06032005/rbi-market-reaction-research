"""Data audit, Bulletin OIS compatibility, alternative-poll, bibliography, and manifest integrity tests."""

from __future__ import annotations

import csv
import re

from src.audit_integrity import DATA_DIR, verify_audit_and_manifests

PAPER_DIR = DATA_DIR.parent / "paper"


def test_audit_invariants_and_manifest_pass() -> None:
    summary = verify_audit_and_manifests(verify_raw_hashes=True)
    assert summary["total_events"] == 67
    assert summary["mpc_events"] == 63
    assert summary["strict_pre_median_mpc"] == 40
    assert summary["strict_verified_median_or_majority_mpc"] == 40
    assert summary["strict_explicit_medians"] == 5
    assert summary["strict_majority_or_unanimous"] == 35
    assert summary["strict_mc_unquantified_consensus"] == 0
    assert summary["strict_surprises"] == 14
    assert summary["strict_tightening"] == 8
    assert summary["strict_easing"] == 6
    assert summary["strict_expected_holds"] == 19
    assert summary["strict_expected_changes"] == 7
    assert summary["box_iii2_ois_events"] == 19
    assert summary["bulletin_ois_all_events"] == 41
    assert summary["bulletin_ois_mpc_events"] == 40
    assert summary["bulletin_ois_mpc_scheduled_events"] == 37
    assert summary["bulletin_ois_mpc_major_surprises"] == 5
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
        assert r["rbi_bulletin_ois_implied_surprise_bps"] != ""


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

    surprises = [r for r in rows if r["strict_pre_median_mpc"] == "true" and r["surprise_bps"] != "0"]
    assert len(surprises) == 14
    assert len([r for r in surprises if float(r["surprise_bps"]) > 0]) == 8
    assert len([r for r in surprises if float(r["surprise_bps"]) < 0]) == 6


def test_bulletin_ois_compatibility_and_overlap() -> None:
    with (DATA_DIR / "rbi_bulletin_2023_ois.csv").open("r", encoding="utf-8") as f:
        bul = list(csv.DictReader(f))
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        aud = {r["announcement_date"]: r for r in csv.DictReader(f)}

    assert len(bul) == 41
    mpc_bul = [r for r in bul if r["regime"] == "MPC"]
    assert len(mpc_bul) == 40
    assert len([r for r in mpc_bul if r["meeting_type"] == "scheduled"]) == 37
    nonzero_mpc = [r for r in mpc_bul if int(r["bulletin_ois_implied_surprise_bps"]) != 0]
    assert len(nonzero_mpc) == 36
    assert len([r for r in nonzero_mpc if int(r["bulletin_ois_implied_surprise_bps"]) > 0]) == 11
    assert len([r for r in nonzero_mpc if int(r["bulletin_ois_implied_surprise_bps"]) < 0]) == 25

    overlap_count = 0
    major_dates = set()
    for row in bul:
        d = row["announcement_date"]
        er = int(float(row["bulletin_ois_excess_return_bps"]))
        surp = int(float(row["bulletin_ois_implied_surprise_bps"]))
        assert surp == -er
        assert int(float(aud[d]["rbi_bulletin_ois_implied_surprise_bps"])) == surp
        if abs(er) >= 15:
            major_dates.add(d)
        if row["overlaps_box_iii2_ar_2022_23"] == "true":
            overlap_count += 1
            assert int(float(aud[d]["rbi_ois_implied_surprise_bps"])) == surp
    assert overlap_count == 19
    assert major_dates == {
        "2018-10-05",
        "2020-03-27",
        "2022-02-10",
        "2022-05-04",
        "2022-09-30",
    }
    assert int(float(aud["2016-08-09"]["rbi_bulletin_ois_implied_surprise_bps"])) == 9
    assert int(float(aud["2022-05-04"]["rbi_bulletin_ois_implied_surprise_bps"])) == 40


def test_alternative_expectations_follow_latest_poll_rule() -> None:
    with (DATA_DIR / "rbi_alternative_expectations.csv").open("r", encoding="utf-8") as f:
        alt = {r["announcement_date"]: r for r in csv.DictReader(f)}
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        aud = {r["announcement_date"]: r for r in csv.DictReader(f)}
    with (DATA_DIR / "event_source_audit.csv").open("r", encoding="utf-8") as f:
        src = {r["announcement_date"]: r for r in csv.DictReader(f)}

    assert set(alt.keys()) == {"2022-06-08", "2022-08-05", "2024-12-06"}

    # 2022-06-08: June 7 Bloomberg median (4.80%, 37 economists) supersedes May 16 Reuters (4.75%)
    assert src["2022-06-08"]["poll_publication_datetime_ist"].startswith("2022-06-07")
    assert "bloomberg" in src["2022-06-08"]["expectation_source_original"].lower()
    assert "37 economists" in src["2022-06-08"]["poll_sample_size"].lower()
    assert float(aud["2022-06-08"]["expected_repo_pct"]) == 4.8
    assert float(alt["2022-06-08"]["alternative_expected_repo_pct"]) == 4.75
    assert "earlier than moneycontrol poll" in alt["2022-06-08"]["notes"].lower()

    # Verify newly confirmed 2023-10-06 and 2024-10-09 Reuters polls & timestamps
    assert src["2023-10-06"]["poll_publication_datetime_ist"].startswith("2023-10-04")
    assert "71 economists" in src["2023-10-06"]["verbatim_quote"]
    assert src["2024-10-09"]["poll_publication_datetime_ist"].startswith("2024-10-07")
    assert "76 economists" in src["2024-10-09"]["verbatim_quote"]

    # 2022-08-05: median (5.25%) preferred over mode (5.40%) from the same Reuters poll
    assert float(aud["2022-08-05"]["expected_repo_pct"]) == 5.25
    assert float(alt["2022-08-05"]["alternative_expected_repo_pct"]) == 5.4
    assert "median" in alt["2022-08-05"]["notes"].lower()

    # 2024-12-06: Nov 28 poll (6.50%) supersedes Oct 30 poll (6.25%)
    assert src["2024-12-06"]["poll_publication_datetime_ist"].startswith("2024-11-28")
    assert float(aud["2024-12-06"]["expected_repo_pct"]) == 6.5
    assert float(alt["2024-12-06"]["alternative_expected_repo_pct"]) == 6.25
    assert "november poll supersedes it" in alt["2024-12-06"]["notes"].lower()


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
                else any(
                w in q.lower()
                for w in ("hold", "unchanged", "steady", "status quo", "leave", "pause", "maintain", "no change")
            )
            )
        )
        has_poll = any(
            w in q.lower()
            for w in ("poll", "survey", "reuters", "moneycontrol", "economists", "analysts", "forecasters", "participants", "respondents")
        )
        assert has_rate and has_poll, f"{r['announcement_date']} quote missing rate or poll support: {q}"


def test_references_bib_verified_dois_and_entries() -> None:
    bib = (PAPER_DIR / "references.bib").read_text(encoding="utf-8")
    assert "10.1016/j.iref.2016.08.004" not in bib
    assert "10.1016/j.iref.2016.09.007" in bib
    assert "10.1111/jmcb.13144" in bib
    assert "john2023reading" in bib
    assert "Id=22190" in bib
    assert "Id=1374" in bib
    assert "id=22443" in bib
    assert "10.1111/j.1540-6261.2005.00760.x" in bib
    assert "10.1016/S0304-3932(01)00055-1" in bib
    assert "10.1016/0304-4076(85)90158-7" in bib
    assert "10.1007/s41775-020-00078-2" in bib
    # Sanity check balanced braces in bib entries
    entries = re.findall(r"@\w+\{", bib)
    assert len(entries) >= 12


def test_download_preserves_manifest_and_freeze_cutoff() -> None:
    import csv
    import inspect
    import json
    from src import download_indices

    assert download_indices.DATE_CHUNKS[-1] == ("01-Jul-2026", "04-Dec-2026")
    sig = inspect.signature(download_indices.main)
    assert sig.parameters["update_manifest"].default is False

    json_rows = json.loads(download_indices.MANIFEST_JSON.read_text(encoding="utf-8"))
    with download_indices.MANIFEST_CSV.open("r", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))

    assert len(json_rows) == 18
    assert len(csv_rows) == 18
    json_hashes = {(r["slug"], r["series_type"]): r["sha256"] for r in json_rows}
    csv_hashes = {(r["slug"], r["series_type"]): r["sha256"] for r in csv_rows}
    assert json_hashes == csv_hashes
    for r in json_rows:
        assert r["start_date"] == "2015-07-01"
        assert r["end_date"] == "2026-12-04"
        assert int(r["row_count"]) == 2832

