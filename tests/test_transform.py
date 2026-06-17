import pytest
import pandas as pd
from utils.transform import transform_data


def make_raw_data(**overrides):
    """Helper: buat 1 baris data mentah valid, dengan opsi override."""
    base = {
        "Title": "Kaos Keren",
        "Price": "$25.00",
        "Rating": "Rating: ⭐ 4.5 / 5",
        "Colors": "3 Colors",
        "Size": "Size: M",
        "Gender": "Gender: Men",
        "timestamp": "2024-01-01 10:00:00",
    }
    base.update(overrides)
    return [base]


# ─── Input kosong ─────────────────────────────────────────────────────────────

def test_transform_raises_on_empty_input():
    """Harus raise ValueError jika input kosong."""
    with pytest.raises(ValueError):
        transform_data([])


# ─── Kolom Price ──────────────────────────────────────────────────────────────

def test_price_converted_to_rupiah():
    """$25.00 harus menjadi 400000.0 (25 * 16000)."""
    df = transform_data(make_raw_data())
    assert df["Price"].iloc[0] == pytest.approx(400000.0)


def test_price_is_float():
    """Kolom Price harus bertipe float."""
    df = transform_data(make_raw_data())
    assert df["Price"].dtype == float


# ─── Kolom Rating ─────────────────────────────────────────────────────────────

def test_rating_is_float():
    """Kolom Rating harus bertipe float."""
    df = transform_data(make_raw_data())
    assert df["Rating"].dtype == float


def test_rating_value_correct():
    """Rating 4.5 harus tersimpan sebagai 4.5."""
    df = transform_data(make_raw_data())
    assert df["Rating"].iloc[0] == pytest.approx(4.5)


def test_invalid_rating_removed():
    """Baris dengan 'Invalid Rating' harus dihapus."""
    data = make_raw_data(Rating="Invalid Rating")
    df = transform_data(data)
    assert df.empty


# ─── Kolom Colors ─────────────────────────────────────────────────────────────

def test_colors_is_int():
    """Kolom Colors harus bertipe int."""
    df = transform_data(make_raw_data())
    assert df["Colors"].dtype == int


def test_colors_value_correct():
    """'3 Colors' harus menjadi 3."""
    df = transform_data(make_raw_data())
    assert df["Colors"].iloc[0] == 3


# ─── Kolom Size & Gender ──────────────────────────────────────────────────────

def test_size_prefix_removed():
    """'Size: M' harus menjadi 'M'."""
    df = transform_data(make_raw_data())
    assert df["Size"].iloc[0] == "M"


def test_gender_prefix_removed():
    """'Gender: Men' harus menjadi 'Men'."""
    df = transform_data(make_raw_data())
    assert df["Gender"].iloc[0] == "Men"


# ─── Pembersihan data ─────────────────────────────────────────────────────────

def test_unknown_product_removed():
    """Baris dengan Title 'Unknown Product' harus dihapus."""
    data = make_raw_data(Title="Unknown Product")
    df = transform_data(data)
    assert df.empty


def test_duplicates_removed():
    """Baris duplikat harus dihapus."""
    data = make_raw_data() * 3  # 3 baris identik
    df = transform_data(data)
    assert len(df) == 1


def test_timestamp_column_exists():
    """Kolom timestamp harus ada di hasil transformasi."""
    df = transform_data(make_raw_data())
    assert "timestamp" in df.columns
