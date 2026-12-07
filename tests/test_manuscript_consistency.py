"""Verify deliverable artifacts, PDF metadata, style rules, and cell-by-cell table consistency."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader


def _fmt_ois(val: str) -> str:
    if not str(val).strip():
        return "—"
    ival = int(round(float(val)))
    return "0 bps" if ival == 0 else f"{ival:+d} bps"

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
PAPER_DIR = REPO_ROOT / "paper"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = RESULTS_DIR / "figures"


def _clean_cell(val: str) -> str:
    txt = val.strip()
    txt = re.sub(r"\*\*([^*]+)\*\*", r"\1", txt)
    txt = re.sub(r"\*([^*]+)\*", r"\1", txt)
    txt = txt.replace("`", "")
    return txt.strip()


def _parse_markdown_tables(md_text: str) -> list[dict]:
    lines = md_text.splitlines()
    tables: list[dict] = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip()):
            header = [_clean_cell(c) for c in ln.strip().strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [_clean_cell(c) for c in lines[i].strip().strip("|").split("|")]
                rows.append(row)
                i += 1
            tables.append({"header": header, "rows": rows})
            continue
        i += 1
    return tables


def test_required_deliverables_and_pdf_metadata() -> None:
    assert (PAPER_DIR / "manuscript.md").is_file()
    assert (PAPER_DIR / "references.bib").is_file()
    pdf_path = PAPER_DIR / "manuscript.pdf"
    assert pdf_path.is_file() and pdf_path.stat().st_size > 100_000
    assert (RESULTS_DIR / "audit_report.md").is_file()

    reader = PdfReader(str(pdf_path))
    assert len(reader.pages) >= 6
    assert reader.metadata is not None
    assert reader.metadata.get("/Author") == "Abhijeet Nayak"
    p1_text = reader.pages[0].extract_text() or ""
    assert "Abhijeet Nayak" in p1_text
    assert "December 4, 2026" in p1_text
    assert "github.com/abhi06032005/rbi-market-reaction-research" in p1_text
    assert "Keywords:" in p1_text

    expected_figs = [
        "fig1_event_timeline.png",
        "fig2_surprise_and_audit_coverage.png",
        "fig3_abs_returns_vs_hold_and_nonevent.png",
        "fig4_sector_return_heatmap.png",
        "fig5_surprise_scatter_hc3.png",
        "fig6_cumulative_persistence_and_robustness.png",
    ]
    for name in expected_figs:
        p = FIGURES_DIR / name
        assert p.is_file() and p.stat().st_size > 50_000


def test_manuscript_tables_match_source_data_cell_by_cell() -> None:
    ms_text = (PAPER_DIR / "manuscript.md").read_text(encoding="utf-8").replace(r"\%", "%")
    tables = _parse_markdown_tables(ms_text)
    assert len(tables) == 6, f"Expected 6 tables in manuscript.md, found {len(tables)}"

    t1, t2, t3, t4, ta1, ta2 = tables

    # --- Table 1: Audit Classification & OIS Sample Counts ---
    with (DATA_DIR / "audited_events.csv").open("r", encoding="utf-8") as f:
        aud = list(csv.DictReader(f))
    with (DATA_DIR / "rbi_bulletin_2023_ois.csv").open("r", encoding="utf-8") as f:
        bul = list(csv.DictReader(f))

    mpc = [r for r in aud if r["regime"] == "MPC"]
    pre_mpc = [r for r in aud if r["regime"] == "pre_MPC"]
    strict = [r for r in mpc if r["strict_pre_median_mpc"] == "true"]
    pre_other = [r for r in mpc if r["audit_status"] == "verified_pre_other"]
    all_pre = [r for r in mpc if r["all_verified_pre_mpc"] == "true"]
    recap = [r for r in mpc if r["audit_status"] == "retrospective_only"]
    unver = [r for r in mpc if r["audit_status"] == "unverified"]
    broad = [r for r in mpc if r["broad_documented_mpc"] == "true"]
    miss = [r for r in mpc if r["audit_status"] == "missing"]
    box = [r for r in mpc if r["rbi_ois_implied_surprise_bps"] != ""]
    bul_mpc = [r for r in bul if r["regime"] == "MPC"]

    t1_map = {r[0]: r[1:] for r in t1["rows"]}
    expected_t1 = {
        "All Checked Economist-Poll Events (2016-02 to 2026-12)": [str(len(aud)), str(sum(r["surprise_bps"] not in ("", "0") for r in aud)), str(sum(r["surprise_bps"] == "0" for r in aud)), str(sum(r["surprise_bps"] == "" for r in aud))],
        "Pre-MPC Context (2016-02 to 2016-08)": [str(len(pre_mpc)), "0", "4", "0"],
        "MPC Era Economist Polls (2016-10 to 2026-12) Total": [str(len(mpc)), str(sum(r["surprise_bps"] not in ("", "0") for r in mpc)), str(sum(r["surprise_bps"] == "0" for r in mpc)), str(len(miss))],
        "— Verified Pre-Poll Median (Main Survey Sample)": [str(len(strict)), "14 (8 tight, 6 ease)", "26 (19 holds, 7 changes)", "0"],
        "— Verified Preview (no poll count)": [str(len(pre_other)), "0", "10", "0"],
        "— All Verified Pre-Announcement MPC": [str(len(all_pre)), "14", "36", "0"],
        "— Post-Announcement Recap Only": [str(len(recap)), "0", "9", "0"],
        "— Unverified / Blocked (403, incl. 2020-03-27)": [str(len(unver)), "1", "1", "0"],
        "— Broad Documented MPC Sample": [str(len(broad)), "15", "46", "0"],
        "— Unscheduled Missing Survey (2020-05-22, 2022-05-04)": [str(len(miss)), "—", "—", "2"],
        "Separate Market OIS: RBI Box III.2 (2020-03 to 2023-02)": [str(len(box)), "16 nonzero (4 major; 4 tight, 12 ease)", "3", "0"],
        "Separate Market OIS: RBI Bulletin MPC (2016-10 to 2023-02)": [str(len(bul_mpc)), "36 nonzero (5 major; 11 tight, 25 ease)", "4", "0"],
    }
    assert set(t1_map.keys()) == set(expected_t1.keys())
    for k, exp_vals in expected_t1.items():
        assert t1_map[k] == exp_vals, f"Table 1 mismatch on {k}: {t1_map[k]} != {exp_vals}"

    # --- Table 2: Day 0 Absolute Returns ---
    rq1 = pd.read_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv")
    bm = pd.read_csv(TABLES_DIR / "non_event_weekday_benchmark.csv").set_index("slug")
    abs_d0 = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0")].set_index("slug")
    slug_order = ["nifty_50", "nifty_bank", "nifty_it", "nifty_auto", "nifty_pharma", "nifty_realty", "nifty_fmcg", "nifty_metal", "nifty_psu_bank"]

    assert len(t2["rows"]) == 9
    for idx_row, slug in zip(t2["rows"], slug_order, strict=True):
        s = abs_d0.loc[slug]
        b = bm.loc[slug]
        assert s["index_name"] in idx_row[0]
        assert idx_row[1] == f"{s['mean_abs_surprise']:.2f}% ({s['median_abs_surprise']:.2f}%)"
        assert idx_row[2] == f"{s['mean_abs_hold']:.2f}% ({s['median_abs_hold']:.2f}%)"
        assert idx_row[3] == f"{b['mean_abs_ret']:.2f}%"
        assert idx_row[4] == f"{s['diff_mean']:+.2f} pp"
        assert idx_row[5] == f"[{s['bca_ci_low']:+.2f}, {s['bca_ci_high']:+.2f}]"
        assert idx_row[6] == f"{s['perm_p']:.3f}"
        exp_holm = f"{s['perm_p_holm_core7']:.3f}" if pd.notna(s["perm_p_holm_core7"]) else "—"
        assert idx_row[7] == exp_holm
    # Specifically verify Nifty Auto is positive difference
    assert float(abs_d0.loc["nifty_auto", "diff_mean"]) > 0

    # --- Table 3: Individual Surprise Events + 2 Unscheduled ---
    ind = pd.read_csv(TABLES_DIR / "individual_surprise_events.csv")
    aud_map = {r["announcement_date"]: r for r in aud}
    t3_data_rows = [r for r in t3["rows"] if r[0] != "Unscheduled:"]
    assert len(t3_data_rows) == 16
    for row in t3_data_rows:
        d = row[0]
        a = aud_map[d]
        ev = ind[ind["announcement_date"] == d].set_index("slug")
        assert row[1] == f"{float(a['previous_repo_pct']):.2f} → {float(a['actual_repo_pct']):.2f}"
        if a["expected_repo_pct"]:
            assert row[2] == f"{float(a['expected_repo_pct']):.2f}"
            assert row[3] == f"{int(a['surprise_bps']):+d}"
        else:
            assert row[2] == "—"
            assert row[3] == "missing"
        assert row[5] == f"{ev.loc['nifty_50', 'ret_0']:+.2f}%"
        assert row[6] == f"{ev.loc['nifty_bank', 'ret_0']:+.2f}%"
        assert row[7] == f"{ev.loc['nifty_realty', 'ret_0']:+.2f}%"
        if d == "2026-12-04":
            assert row[8] == "cut off"
            assert row[9] == "cut off"
        else:
            assert row[8] == f"{ev.loc['nifty_50', 'ret_0_5']:+.2f}%"
            assert row[9] == f"{ev.loc['nifty_bank', 'ret_0_5']:+.2f}%"
        assert row[10] == _fmt_ois(a["rbi_ois_implied_surprise_bps"])

    # --- Table 4: Day 0 HC3 Regression Slopes ---
    rq2 = pd.read_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv")
    sig_d0 = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0")].set_index("slug")
    assert len(t4["rows"]) == 9
    for idx_row, slug in zip(t4["rows"], slug_order, strict=True):
        s = sig_d0.loc[slug]
        assert s["index_name"] in idx_row[0]
        assert idx_row[1] == f"{s['beta_per_25bps']:+.2f} pp"
        assert idx_row[2] == f"[{s['hc3_ci_low']:+.2f}, {s['hc3_ci_high']:+.2f}]"
        assert idx_row[3] == f"{s['p_value_hc3']:.3f}"
        exp_holm = f"{s['p_holm_core7']:.3f}" if pd.notna(s["p_holm_core7"]) else "—"
        assert idx_row[4] == exp_holm
        assert idx_row[5] == f"{s['r_squared']:.3f}"

    # --- Table A1: Sensitivity Checks (14 specs including Box III.2 and Bulletin Nov 2023 OIS) ---
    ts_df = pd.read_csv(TABLES_DIR / "timestamp_sensitivity_2022_05_04.csv")
    ta1_spec_map = [
        ("Main Strict Pre-Poll Median MPC", rq2, "strict_mpc", "ret_0"),
        ("All Verified Pre-Announcement MPC", rq2, "all_verified_pre_mpc", "ret_0"),
        ("Broad Documented MPC", rq2, "broad_mpc", "ret_0"),
        ("Broad MPC Scheduled-Only", rq2, "broad_mpc_scheduled_only", "ret_0"),
        ("Alternative Economist Polls (alt CSV)", rq2, "strict_mpc_alt_expectations", "ret_0"),
        ("Excluding 2020 COVID Year", rq2, "strict_mpc_no_2020", "ret_0"),
        ("Early Subperiod (2016–2021)", rq2, "strict_mpc_early_2016_2021", "ret_0"),
        ("Recent Subperiod (2022–2026)", rq2, "strict_mpc_recent_2022_2026", "ret_0"),
        ("Total Return Index (TRI, Main MPC)", rq2, "strict_mpc_tri", "ret_0"),
        ("Market OIS: Box III.2 Scheduled Only", rq2, "rbi_ois_box_iii2_scheduled_only", "ret_0"),
        ("Market OIS: Box III.2 All Meetings", rq2, "rbi_ois_box_iii2_all", "ret_0"),
        ("Market OIS: Bulletin Scheduled MPC", rq2, "rbi_ois_bulletin_2023_mpc_scheduled_only", "ret_0"),
        ("Market OIS: Bulletin All MPC (2016–2023)", rq2, "rbi_ois_bulletin_2023_mpc_all", "ret_0"),
        ("Market OIS: Bulletin MPC (May 4 -> May 5)", ts_df, "rbi_ois_bulletin_2023_20220504_shifted_to_may05", "ret_0"),
    ]
    assert len(ta1["rows"]) == len(ta1_spec_map)
    for m_row, (label, df_src, samp, outc) in zip(ta1["rows"], ta1_spec_map, strict=True):
        assert m_row[0] == label
        n50 = df_src[(df_src["sample"] == samp) & (df_src["outcome"] == outc) & (df_src["slug"] == "nifty_50")].iloc[0]
        bnk = df_src[(df_src["sample"] == samp) & (df_src["outcome"] == outc) & (df_src["slug"] == "nifty_bank")].iloc[0]
        assert m_row[1] == str(int(n50["n_total"]))
        assert m_row[2] == str(int(n50["n_nonzero_surprise"]))
        assert m_row[3] == f"{n50['beta_per_25bps']:+.2f} pp [{n50['hc3_ci_low']:+.2f}, {n50['hc3_ci_high']:+.2f}]"
        assert m_row[4] == f"{n50['p_value_hc3']:.3f}"
        assert m_row[5] == f"{bnk['beta_per_25bps']:+.2f} pp [{bnk['hc3_ci_low']:+.2f}, {bnk['hc3_ci_high']:+.2f}]"
        assert m_row[6] == f"{bnk['p_value_hc3']:.3f}"

    # --- Table A2: Secondary Benchmark-Adjusted & Multi-Day Windows ---
    mrel = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "mrel_0")].set_index("slug")
    mmar = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "mm_ar_0")].set_index("slug")
    r01 = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0_1")].set_index("slug")
    r05 = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0_5")].set_index("slug")
    rm1 = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_m1")].set_index("slug")
    abs05 = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0_5")].set_index("slug")
    assert len(ta2["rows"]) == 9
    for idx_row, slug in zip(ta2["rows"], slug_order, strict=True):
        if slug == "nifty_50":
            assert idx_row[1] == "—"
            assert idx_row[2] == "—"
        else:
            assert idx_row[1] == f"{mrel.loc[slug, 'beta_per_25bps']:+.2f} pp ({mrel.loc[slug, 'p_value_hc3']:.3f})"
            assert idx_row[2] == f"{mmar.loc[slug, 'beta_per_25bps']:+.2f} pp ({mmar.loc[slug, 'p_value_hc3']:.3f})"
        assert idx_row[3] == f"{r01.loc[slug, 'beta_per_25bps']:+.2f} pp ({r01.loc[slug, 'p_value_hc3']:.3f})"
        assert idx_row[4] == f"{r05.loc[slug, 'beta_per_25bps']:+.2f} pp ({r05.loc[slug, 'p_value_hc3']:.3f})"
        assert idx_row[5] == f"{rm1.loc[slug, 'beta_per_25bps']:+.2f} pp ({rm1.loc[slug, 'p_value_hc3']:.3f})"
        assert idx_row[6] == f"{abs05.loc[slug, 'perm_p']:.3f}"


def test_audit_report_tables_match_source_data() -> None:
    ar_text = (RESULTS_DIR / "audit_report.md").read_text(encoding="utf-8")
    ar_tables = _parse_markdown_tables(ar_text)
    assert len(ar_tables) == 4, f"Expected 4 tables in audit_report.md, found {len(ar_tables)}"

    yf_tbl, abs_tbl, reg_tbl, ois_tbl = ar_tables
    assert len(yf_tbl["rows"]) == 9
    assert len(abs_tbl["rows"]) == 9
    assert len(reg_tbl["rows"]) == 9
    assert len(ois_tbl["rows"]) == 10

    rq1 = pd.read_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv")
    rq2 = pd.read_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv")
    ts_df = pd.read_csv(TABLES_DIR / "timestamp_sensitivity_2022_05_04.csv")
    abs_d0 = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0")].set_index("slug")
    sig_d0 = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0")].set_index("slug")
    slug_order = ["nifty_50", "nifty_bank", "nifty_it", "nifty_auto", "nifty_pharma", "nifty_realty", "nifty_fmcg", "nifty_metal", "nifty_psu_bank"]

    for row, slug in zip(abs_tbl["rows"], slug_order, strict=True):
        s = abs_d0.loc[slug]
        assert row[4] == f"{s['diff_mean']:+.2f} pp"
        assert row[6] == f"{s['perm_p']:.3f}"

    for row, slug in zip(reg_tbl["rows"], slug_order, strict=True):
        s = sig_d0.loc[slug]
        assert row[1] == f"{s['beta_per_25bps']:+.2f} pp"
        assert row[4] == f"{s['p_value_hc3']:.3f}"

    # Verify Section 3C Market OIS rows match rq2 & ts_df
    ois_checks = [
        (rq2, "rbi_ois_box_iii2_all", "nifty_50"),
        (rq2, "rbi_ois_box_iii2_all", "nifty_bank"),
        (rq2, "rbi_ois_box_iii2_scheduled_only", "nifty_50"),
        (rq2, "rbi_ois_box_iii2_scheduled_only", "nifty_bank"),
        (rq2, "rbi_ois_bulletin_2023_mpc_all", "nifty_50"),
        (rq2, "rbi_ois_bulletin_2023_mpc_all", "nifty_bank"),
        (rq2, "rbi_ois_bulletin_2023_mpc_scheduled_only", "nifty_50"),
        (rq2, "rbi_ois_bulletin_2023_mpc_scheduled_only", "nifty_bank"),
        (ts_df, "rbi_ois_bulletin_2023_20220504_shifted_to_may05", "nifty_50"),
        (ts_df, "rbi_ois_bulletin_2023_20220504_shifted_to_may05", "nifty_bank"),
    ]
    for row, (df_src, samp, slug) in zip(ois_tbl["rows"], ois_checks, strict=True):
        s = df_src[(df_src["sample"] == samp) & (df_src["outcome"] == "ret_0") & (df_src["slug"] == slug)].iloc[0]
        assert row[2] == str(int(s["n_total"]))
        assert row[3] == str(int(s["n_nonzero_surprise"]))
        assert row[4] == f"{s['beta_per_25bps']:+.2f} pp"
        assert row[5] == f"[{s['hc3_ci_low']:+.2f}, {s['hc3_ci_high']:+.2f}]"
        assert row[6] == f"{s['p_value_hc3']:.3f}"


def test_manuscript_and_report_audit_rules_enforced() -> None:
    ms = (PAPER_DIR / "manuscript.md").read_text(encoding="utf-8")
    ar = (RESULTS_DIR / "audit_report.md").read_text(encoding="utf-8")
    rm = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

    # Metadata & disclosures
    assert "**Author:** Abhijeet Nayak" in ms
    assert "December 4, 2026" in ms
    assert "https://github.com/abhi06032005/rbi-market-reaction-research" in ms
    assert "**Keywords:**" in ms
    assert "AI Assistance" in ms
    assert "10.1016/j.iref.2016.09.007" in ms
    assert "Id=22190" in ms

    # Required fixes reflected in prose
    for doc in (ms, ar, rm):
        low = re.sub(r"[*`]", "", doc.lower())
        assert "8 tightening" in low
        assert "6 easing" in low
        assert "7 each" not in low
        assert "7 tightening and 7 easing" not in low
        assert "right-censor" not in low
        assert "robustness battery" not in low
        assert "directional slopes" not in low
        assert "specification invariance" not in low
        assert "pp" in doc

    assert "19 holds" in ms or "19 rate holds" in ms
    assert "six trading sessions" in ms.lower()
    assert "economist survey" in ms.lower()
    assert "market-implied" in ms.lower()
    assert "nifty auto" in ms.lower() and "+0.02 pp" in ms
    assert "across every index, unexpected decisions" not in ms.lower()
    assert "only the unscheduled may 4, 2022" not in ms.lower()
    assert "confirming markets digested" not in ms.lower()
    assert "10.1016/j.iref.2016.08.004" not in ms

    # Abstract word count (150-200 words, plain English)
    abs_match = re.search(r"## Abstract\s*\n(.*?)\n---", ms, flags=re.DOTALL)
    assert abs_match is not None, "Abstract section not found"
    abstract_text = abs_match.group(1).strip()
    ws_words = len(abstract_text.split())
    hyphen_words = len(re.findall(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)?", abstract_text))
    assert 150 <= ws_words <= 200, f"Abstract whitespace word count {ws_words} outside 150-200"
    assert 150 <= hyphen_words <= 200, f"Abstract token word count {hyphen_words} outside 150-200"

    # Accurate RBI OIS excess return definition, 5 major surprises distinction, and factual AI disclosure
    for doc in (ms, ar):
        doc_low = re.sub(r"[*`]", "", doc.lower())
        assert "excess return" in doc_low
        assert "fixed" in doc_low and "overnight mibor" in doc_low and "realized" in doc_low
        assert "5 major" in doc_low or "five major" in doc_low
    assert "were reviewed by the author" not in ms.lower()
    assert "verified by the author" not in ms.lower()

    # Every line in manuscript.md must have balanced inline code and inline math delimiters
    for idx, line in enumerate(ms.splitlines(), start=1):
        assert line.count("`") % 2 == 0, f"Unbalanced backtick on line {idx}: {line}"
        assert line.count("$") % 2 == 0, f"Unbalanced $ delimiter on line {idx}: {line}"
