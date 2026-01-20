import asyncio
import requests
from bs4 import BeautifulSoup
from telegram import Bot

# ================= KONFIGURASI =================
TOKEN = 'YOUR_BOT_TOKEN_HERE'       # Ganti dengan Token BotFather
CHAT_ID = 'YOUR_CHAT_ID_HERE'       # Ganti dengan ID Channel (-100xxxx)
URL_TARGET = 'https://tekno.kompas.com/'
CHECK_INTERVAL = 60                  # Cek setiap 60 detik
# ===============================================

# Memori sementara untuk mencegah posting ulang berita yang sama
last_posted_link = None

async def scrape_data():
    """
    Fungsi untuk mengambil Judul dan Link terbaru dari Kompas Tekno
    Menggunakan logika yang sudah sukses di tes_scrape_2.py
    """
    print(">> Sedang mengecek website...", end="\r")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(URL_TARGET, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # --- LOGIKA PENCARIAN ELEMEN ---
            # Kita cari elemen <a> dengan class 'article__link' (Standar Kompas)
            items = soup.find_all('a', class_='article__link')
            
            # Jika cara 1 gagal, coba cari h3 dengan class 'articleTitle'
            if not items:
                items = soup.find_all('h3', class_='articleTitle')

            if items:
                # Ambil item paling atas (terbaru)
                terbaru = items[0]
                
                # Ekstrak Judul
                judul = terbaru.get_text(strip=True)
                
                # Ekstrak Link
                if terbaru.name == 'a':
                    link = terbaru['href']
                else:
                    link_tag = terbaru.find('a')
                    link = link_tag['href'] if link_tag else None

                if link:
                    return {'judul': judul, 'link': link}
            
    except Exception as e:
        print(f"\n[Error Scraping] {e}")
    
    return None

async def main():
    global last_posted_link
    print("=== BOT AUTO UPDATE BERJALAN ===")
    print(f"Target: {URL_TARGET}")
    print("Tekan Ctrl+C untuk berhenti.\n")

    # Inisialisasi Bot
    bot = Bot(token=TOKEN)

    while True:
        # 1. Ambil data terbaru
        data = await scrape_data()

        # 2. Cek apakah ada data dan apakah datanya BARU?
        if data:
            current_link = data['link']
            current_title = data['judul']

            # Jika ini pertama kali jalan ATAU linknya beda dengan yang terakhir dipost
            if last_posted_link != current_link:
                
                print(f"\n\n[BARU] Menemukan Berita Baru!")
                print(f"Judul: {current_title}")
                
                # Susun Pesan
                pesan = f"📢 **UPDATE TERBARU**\n\n{current_title}\n\nBaca selengkapnya:\n{current_link}"

                try:
                    # Kirim ke Telegram
                    await bot.send_message(chat_id=CHAT_ID, text=pesan)
                    print("✅ Berhasil terkirim ke Telegram.")
                    
                    # Update memori agar tidak diposting lagi
                    last_posted_link = current_link
                    
                except Exception as e:
                    print(f"❌ Gagal kirim Telegram: {e}")
            
        # 3. Tunggu sebelum cek lagi
        await asyncio.sleep(CHECK_INTERVAL)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBot dimatikan.")