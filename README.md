# Telegram Bot: Auto Scrape & Update Content

Proyek ini adalah bot Telegram berbasis Python yang dirancang untuk memantau (scrape) website target secara otomatis dan memposting konten terbaru ke Channel/Group Telegram secara real-time.

Cocok digunakan untuk portal berita, notifikasi harga produk, atau monitoring konten blog.

## 🚀 Fitur Utama

*   **Automated Web Scraping:** Menggunakan `BeautifulSoup` dan `Requests` untuk mengambil data dari HTML website.
*   **Real-time Updates:** Bot berjalan di background dan mengecek pembaruan setiap interval waktu tertentu (default: 60 detik).
*   **Smart Duplicate Check:** Mencegah bot memposting konten yang sama berulang kali (spam prevention).
*   **Auto Posting:** Terintegrasi langsung dengan Telegram Bot API untuk mengirim pesan ke Channel atau Group.

## 🛠️ Teknologi yang Digunakan

*   [Python 3.x](https://www.python.org/)
*   [Python Telegram Bot](https://github.com/python-telegram-bot/python-telegram-bot) (Wrapper API)
*   [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) (Parsing HTML)
*   [Requests](https://docs.python-requests.org/) (HTTP Client)

## 📂 Struktur Project

```text
├── bot.py             # Script utama (Main logic)
├── requirements.txt   # Daftar library dependencies
└── README.md          # Dokumentasi proyek