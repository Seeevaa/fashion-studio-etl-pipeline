Siap, sori bikin bingung sebelumnya! Ini konten utuh `README.md` dalam satu kotak kode. Kamu tinggal arahkan kursor ke pojok kanan atas kotak ini, klik **Copy**, lalu langsung *paste* mentah-mentah ke file `README.md` kamu di VS Code.

```markdown
# Modular ETL Data Pipeline with Automated Testing

A robust, production-ready micro ETL (Extract, Transform, Load) pipeline built with Python to fetch, sanitize, and sync e-commerce product data from the Fashion Studio platform. This project is designed following industry-standard software engineering principles, ensuring modularity, data integrity, and strict testing compliance.

## 🚀 Features

- **Extract (`extract.py`)**: Fault-tolerant data ingestion handling up to 50 web pages with network timeout guardrails, granular try-except exception handling per product card, and polite scraping via API throttling (1-second delay).
- **Transform (`transform.py`)**: Schema enforcement and memory-efficient data cleansing powered by Pandas. Features include currency normalization (USD to IDR calculation), regex-driven text token extraction, missing value (`NaN`) elimination, and strict deduplication.
- **Load (`load.py`)**: Secure multi-target destination sync. Synchronizes cleaned data concurrently into a local cross-platform CSV file and a cloud destination via Google Sheets API utilizing OAuth2 Service Account authentication.
- **Testing & Quality Assurance**: Fully integrated unit testing suite using `pytest` with code coverage tracking via `coverage` to ensure zero-breakage pipeline orchestration.

---

## 🛠️ Project Structure

```text
├── utils/
│   ├── extract.py                  # Data ingestion layer (Polite Scraper)
│   ├── transform.py                # Data processing and cleansing engine
│   └── load.py                     # Multi-target storage & API dispatcher
├── tests/                          # Automated unit tests directory
├── main.py                         # Pipeline orchestration entry point
├── requirements.txt                # Project dependencies
├── .gitignore                      # Git exclusion rules for credentials and cache
└── google-sheets-api.json.example  # Public structural template for Google API

```

---

## ⚙️ Setup & Installation Instructions

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME

```

### 2. Install Project Dependencies

Make sure you have Python 3.8+ installed, then run:

```bash
pip install -r requirements.txt

```

### 3. Configure Google Sheets API

To prevent credential leaks, the production API key file is ignored by Git. Follow these steps to set it up:

1. Go to the **Google Cloud Console**, enable the **Google Sheets API**, and create a **Service Account**.
2. Download the service account credentials as a **JSON** file.
3. Place the downloaded JSON file in the **root directory** of this project and rename it to exactly `google-sheets-api.json`.
4. *(Note: You can refer to `google-sheets-api.json.example` to see the expected structural format).*
5. Open your target Google Sheet in your browser and **Share** it with the `client_email` address found inside your `google-sheets-api.json` file (give it *Editor* permissions).

---

## 🏃‍♂️ Running the Project

### Run the ETL Pipeline

To execute the full data pipeline from extraction to cloud synchronization, simply run the main orchestrator:

```bash
python main.py

```

### Run Automated Unit Tests

To execute the test suite and verify code reliability:

```bash
pytest

```

### Generate Test Coverage Report

To inspect which lines of code are covered by your tests:

```bash
coverage run -m pytest
coverage report

```

```

```