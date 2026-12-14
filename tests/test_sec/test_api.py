import pandas as pd

import finagg


def test_get_cik() -> None:
    assert finagg.sec.api.get_cik("AAPL") == "0000320193"


def test_get_ticker() -> None:
    assert finagg.sec.api.get_ticker("0000320193") == "AAPL"


def test_submissions_get() -> None:
    finagg.sec.api.submissions.get(ticker="AAPL")


def test_tickers_get() -> None:
    finagg.sec.api.tickers.get()


def test_filter_original_filings_keeps_late_filer() -> None:
    """A 10-K filed long after period end is still the original filing, and
    comparative columns in later filings are not.
    """
    df = pd.DataFrame(
        {
            "tag": ["Revenues"] * 3,
            "units": ["USD"] * 3,
            "start": ["2023-07-01", "2023-07-01", "2023-07-01"],
            "end": ["2024-06-30"] * 3,
            "filed": ["2025-02-25", "2025-08-28", "2026-08-31"],
            "fy": [2024, 2025, 2026],
            "fp": ["FY"] * 3,
            "form": ["10-K"] * 3,
            "val": [1, 1, 1],
        }
    )
    out = finagg.sec.api.filter_original_filings(df, form="10-K", units="USD")
    assert out["filed"].tolist() == ["2025-02-25"]
    assert out["fy"].tolist() == [2024]
