import requests
import time
from datetime import datetime
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def fetch_page_content(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"[-] Gagal mengambil data dari URL {url}: {e}")
        return None

def scrape_main():
    base_url = "https://fashion-studio.dicoding.dev/page{}"
    raw_data = []
    
    # Looping halaman 1 sampai 50
    for page in range(1, 51):
        if page == 1:
            url = "https://fashion-studio.dicoding.dev/"
        else:
            url = f"https://fashion-studio.dicoding.dev/page{page}"
        
        print(f"[+] Mengekstrak halaman {page}...")
        
        content = fetch_page_content(url)
        if not content:
            continue
            
        # === FIX INDENTASI: Semua kode di bawah ini masuk ke dalam perulangan halaman ===
        soup = BeautifulSoup(content, "html.parser")
        
        # Mengunci pembungkus kartu produk sesuai gambar inspect kamu
        products = soup.find_all("div", class_="collection-card") 
        
        for prod in products:
            try:
                details = prod.find("div", class_="product-details")
                if not details:
                    continue
                
                # Mengambil judul dan harga secara spesifik
                title = details.find("h3", class_="product-title").text.strip()
                price = details.find("span", class_="price").text.strip()
                
                # TRIK SAKTI SEVA: Memanggil tag <p> berdasarkan urutan indeks
                p_tags = details.find_all("p")
                rating = p_tags[0].text.strip() if len(p_tags) > 0 else ""
                colors = p_tags[1].text.strip() if len(p_tags) > 1 else ""
                size = p_tags[2].text.strip() if len(p_tags) > 2 else ""
                gender = p_tags[3].text.strip() if len(p_tags) > 3 else ""
                
                raw_data.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
            except Exception:
                continue
                
        # Jeda throttling 1 detik per halaman agar sopan dengan server tujuan
        time.sleep(1) 
        
    return raw_data # Kembalikan data list mentah ke main.py