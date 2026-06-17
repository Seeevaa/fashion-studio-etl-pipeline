from utils.extract import scrape_main
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_google_sheets

def main():
    print("=== MEMULAI PROSES ETL PIPELINE COMPONENT ===")
    
    # 1. EXTRACT
    raw_list = scrape_main()
    
    # 2. TRANSFORM
    cleaned_df = transform_data(raw_list)
    
    # 3. LOAD
    if not cleaned_df.empty:
        SPREADSHEET_ID = "13kxYHX-dBoQnr_0OmI1TTQ9gKAacXwSDQ6C_HBX6o7w"
        
        # Jalankan load dan tampung status keberhasilannya
        success_csv = load_to_csv(cleaned_df)
        success_sheets = load_to_google_sheets(cleaned_df, SPREADSHEET_ID)
        
        # 3. VALIDASI HASIL PROSES LOAD
        if success_csv and success_sheets:
            print("=== PROSES ETL SELESAI DENGAN SUKSES! ===")
        else:
            print("[-] PROSES ETL SELESAI DENGAN KEGAGALAN (Periksa log error di atas).")
    else:
        print("[-] Proses dihentikan karena DataFrame kosong.")

if __name__ == "__main__":
    main()