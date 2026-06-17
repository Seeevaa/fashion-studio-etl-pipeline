import os
import pandas as pd
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def load_to_csv(cleaned_df):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__)) # Jalur folder 'utils'
        project_dir = os.path.dirname(current_dir) # Naik satu tingkat ke folder utama proyek
        
        PATH_CSV = os.path.join(project_dir, "products.csv")
        
        os.makedirs(os.path.dirname(PATH_CSV), exist_ok=True)
        
        cleaned_df.to_csv(PATH_CSV, index=False) 
        print(f"[+] Sukses memuat data ke berkas: {PATH_CSV}")
        return True
    except Exception as e:
        print(f"[-] Gagal menyimpan ke CSV: {e}")
        return False

def load_to_google_sheets(df, spreadsheet_id, sheet_name="Sheet1"):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_dir = os.path.dirname(current_dir)
        
        PATH_JSON = os.path.join(project_dir, "google-sheets-api.json")
        
        if not os.path.exists(PATH_JSON):
            raise FileNotFoundError(f"Berkas kredensial tidak ditemukan di: {PATH_JSON}. Harap sertakan file 'google-sheets-api.json' di root folder proyek.")
        
        scopes = ['https://www.googleapis.com/auth/spreadsheets']
        creds = Credentials.from_service_account_file(PATH_JSON, scopes=scopes)
        service = build('sheets', 'v4', credentials=creds)
        
        values = [df.columns.values.tolist()] + df.values.tolist()
        body = {'values': values}
        
        service.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id,
            range=sheet_name,
            valueInputOption="RAW",
            insertDataOption="INSERT_ROWS",
            body=body
        ).execute()
        print("[+] Sukses memuat data ke Google Sheets!")
        return True
    except Exception as e:
        print(f"[-] Gagal menyimpan ke Google Sheets: {e}")
        return False