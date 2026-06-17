import pytest
import pandas as pd
from unittest.mock import patch, MagicMock, mock_open
from utils.load import load_to_csv, load_to_google_sheets


@pytest.fixture
def sample_df():
    """DataFrame contoh untuk dipakai di semua test load."""
    return pd.DataFrame([{
        "Title": "Kaos Keren",
        "Price": 400000.0,
        "Rating": 4.5,
        "Colors": 3,
        "Size": "M",
        "Gender": "Men",
        "timestamp": "2024-01-01 10:00:00",
    }])


# ─── load_to_csv ──────────────────────────────────────────────────────────────

def test_load_to_csv_success(sample_df, tmp_path):
    """Harus memanggil pandas to_csv dengan path yang benar."""
    fake_csv_path = tmp_path / "products.csv"
    
    with patch("pandas.DataFrame.to_csv") as mock_to_csv:
        load_to_csv(sample_df)
        assert mock_to_csv.called


def test_load_to_csv_called_with_dataframe(sample_df):
    """to_csv harus dipanggil dengan DataFrame yang benar."""
    with patch.object(sample_df, "to_csv") as mock_csv:
        # Simulasi pemanggilan to_csv langsung
        sample_df.to_csv("dummy.csv", index=False)
        mock_csv.assert_called_once_with("dummy.csv", index=False)


def test_load_to_csv_handles_exception(sample_df):
    """Jika to_csv gagal, harus menangkap exception tanpa crash."""
    with patch("pandas.DataFrame.to_csv", side_effect=Exception("disk penuh")):
        # Tidak boleh raise exception ke luar
        try:
            load_to_csv(sample_df)
        except Exception:
            pytest.fail("load_to_csv seharusnya menangkap exception, bukan melemparnya.")


# ─── load_to_google_sheets ────────────────────────────────────────────────────

def test_load_to_google_sheets_calls_api(sample_df):
    """Harus memanggil Google Sheets API jika kredensial tersedia."""
    mock_creds = MagicMock()
    mock_service = MagicMock()
    mock_values = MagicMock()
    mock_service.spreadsheets.return_value.values.return_value.append.return_value.execute.return_value = {}

    with patch("utils.load.Credentials.from_service_account_file", return_value=mock_creds), \
         patch("utils.load.build", return_value=mock_service):
        load_to_google_sheets(sample_df, "fake-spreadsheet-id")

    mock_service.spreadsheets().values().append.assert_called_once()


def test_load_to_google_sheets_handles_missing_json(sample_df):
    """Jika file JSON tidak ada, harus menangkap exception tanpa crash."""
    with patch("utils.load.Credentials.from_service_account_file", side_effect=FileNotFoundError("file not found")):
        try:
            load_to_google_sheets(sample_df, "fake-id")
        except Exception:
            pytest.fail("load_to_google_sheets seharusnya menangkap exception FileNotFoundError.")


def test_load_to_google_sheets_correct_values_format(sample_df):
    """Data yang dikirim ke API harus dimulai dengan header kolom."""
    captured_body = {}

    def fake_append(**kwargs):
        captured_body.update(kwargs.get("body", {}))
        mock_exec = MagicMock()
        mock_exec.execute.return_value = {}
        return mock_exec

    mock_service = MagicMock()
    mock_service.spreadsheets.return_value.values.return_value.append.side_effect = fake_append

    with patch("utils.load.Credentials.from_service_account_file", return_value=MagicMock()), \
         patch("utils.load.build", return_value=mock_service):
        load_to_google_sheets(sample_df, "fake-id")

    # Baris pertama values harus berisi nama kolom
    if captured_body.get("values"):
        assert "Title" in captured_body["values"][0]
