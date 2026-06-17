import pandas as pd
import numpy as np

def transform_data(raw_list):
    if not raw_list:
        raise ValueError("Data mentah kosong, tidak bisa ditransformasi.")
        
    df = pd.DataFrame(raw_list)
    
    try:
        # 1. Bersihkan Produk Invalid
        df = df[df['Title'] != 'Unknown Product']
        df = df[df['Rating'] != 'Invalid Rating']
        
        # 2. Transformasi Price (Hapus $, ubah ke float, kalikan 16000)
        df['Price'] = df['Price'].str.replace(r'[^\d.]', '', regex=True).astype(float)
        df['Price'] = df['Price'] * 16000
        
        # 3. Transformasi Rating (Ambil angka depannya saja sebelum tanda "/")
        df['Rating'] = df['Rating'].str.extract(r'(\d+\.\d+|\d+)').astype(float)
        
        # 4. Transformasi Colors (Ambil angka murninya saja)
        df['Colors'] = df['Colors'].str.extract(r'(\d+)').astype(int)
        
        # 5. Transformasi Size & Gender (Buang prefiks teks bumbu)
        df['Size'] = df['Size'].str.replace("Size: ", "", case=False).str.strip()
        df['Gender'] = df['Gender'].str.replace("Gender: ", "", case=False).str.strip()
        
        # 6. Sapu Bersih Duplikat dan Nilai Kosong (NaN)
        df = df.dropna()
        df = df.drop_duplicates()
        
        return df
    except Exception as e:
        print(f"[-] Terjadi kesalahan saat transformasi: {e}")
        return pd.DataFrame()