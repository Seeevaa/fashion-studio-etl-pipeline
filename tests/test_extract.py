import pytest
from unittest.mock import patch, MagicMock
from utils.extract import fetch_page_content, scrape_main


# ─── fetch_page_content ───────────────────────────────────────────────────────

def test_fetch_page_content_success():
    """Harus mengembalikan content bytes jika request berhasil."""
    mock_response = MagicMock()
    mock_response.content = b"<html>ok</html>"
    mock_response.raise_for_status = MagicMock()

    with patch("utils.extract.requests.get", return_value=mock_response):
        result = fetch_page_content("https://example.com")

    assert result == b"<html>ok</html>"


def test_fetch_page_content_failure():
    """Harus mengembalikan None jika terjadi RequestException."""
    import requests as req

    with patch("utils.extract.requests.get", side_effect=req.exceptions.RequestException("timeout")):
        result = fetch_page_content("https://example.com")

    assert result is None


# ─── scrape_main ──────────────────────────────────────────────────────────────

FAKE_HTML = """
<html><body>
  <div class="collection-card">
    <div class="product-details">
      <h3 class="product-title">Kaos Keren</h3>
      <span class="price">$25.00</span>
      <p>Rating: ⭐ 4.5 / 5</p>
      <p>3 Colors</p>
      <p>Size: M</p>
      <p>Gender: Men</p>
    </div>
  </div>
</body></html>
""".encode()


def test_scrape_main_returns_list():
    """Harus mengembalikan list berisi dict produk."""
    with patch("utils.extract.fetch_page_content", return_value=FAKE_HTML), \
         patch("utils.extract.time.sleep"):
        result = scrape_main()

    assert isinstance(result, list)
    assert len(result) > 0


def test_scrape_main_has_required_keys():
    """Setiap item harus memiliki semua key yang dibutuhkan."""
    with patch("utils.extract.fetch_page_content", return_value=FAKE_HTML), \
         patch("utils.extract.time.sleep"):
        result = scrape_main()

    required_keys = {"Title", "Price", "Rating", "Colors", "Size", "Gender", "timestamp"}
    for item in result:
        assert required_keys.issubset(item.keys())


def test_scrape_main_correct_values():
    """Nilai yang di-scrape harus sesuai dengan HTML palsu."""
    with patch("utils.extract.fetch_page_content", return_value=FAKE_HTML), \
         patch("utils.extract.time.sleep"):
        result = scrape_main()

    assert result[0]["Title"] == "Kaos Keren"
    assert result[0]["Price"] == "$25.00"


def test_scrape_main_skips_failed_pages():
    """Halaman yang gagal diambil (None) harus dilewati tanpa error."""
    with patch("utils.extract.fetch_page_content", return_value=None), \
         patch("utils.extract.time.sleep"):
        result = scrape_main()

    assert result == []
