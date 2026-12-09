"""Single-command reproducible pipeline runner for the RBI Market Reaction project."""

from __future__ import annotations

import argparse

from src.analysis import DATA_DIR, run_all_analyses
from src.audit_integrity import verify_audit_and_manifests
from src.build_pdf import build_pdf
from src.download_indices import main as download_all
from src.make_figures import generate_all_figures
from src.make_report import generate_audit_report


def run_pipeline(download_indices: bool = False) -> None:
    """Execute data validation, event-study inference, figure export, report, and PDF build."""
    if download_indices:
        print("Downloading official NSE index PRI and TRI series from niftyindices.com (preserving manifest checksums)...")
        download_all(update_manifest=False)

    raw_dir = DATA_DIR / "raw_indices"
    if not raw_dir.is_dir() or len(list(raw_dir.glob("*.csv"))) < 18:
        raise FileNotFoundError(
            "The full pipeline requires 18 permitted local index CSVs in data/raw_indices. "
            "See README.md for local replication and the partial audit command."
        )

    print("1/5 Verifying audited event ledger and index SHA-256 manifests...")
    verify_audit_and_manifests(verify_raw_hashes=True)

    print("2/5 Running event-study alignment, inference (seed=20261207), and sensitivity checks...")
    run_all_analyses()

    print("3/5 Generating six publication-quality figures...")
    generate_all_figures()

    print("4/5 Building audit and replication summary report (results/audit_report.md)...")
    generate_audit_report()

    print("5/5 Compiling preprint PDF (paper/manuscript.pdf)...")
    pdf_path = build_pdf()
    print(f"Pipeline complete. Final PDF: {pdf_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run complete RBI market-reaction pipeline.")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Re-download the official index CSVs when you have written permission for automated collection.",
    )
    args = parser.parse_args()
    run_pipeline(download_indices=args.download)


if __name__ == "__main__":
    main()
