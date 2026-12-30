# Bot Google Form — Testing

Bot Python untuk **menguji pengisian tampilan Google Form milik sendiri** menggunakan data sintetis. Program mengisi satu baris data pada form untuk memeriksa apakah pemetaan pertanyaan dan jawaban sudah sesuai.

> **Penting:** Program ini hanya mengisi form di browser untuk pemeriksaan. Program tidak menekan tombol **Kirim** dan tidak mengirim respons. Jangan gunakan data sintetis untuk menambah sampel survei atau penelitian.

## Fitur

- Membuat 160 baris data dummy.
- Memeriksa daftar pertanyaan dan pilihan pada Google Form.
- Memvalidasi file CSV.
- Mengisi satu baris data dummy ke Google Form testing.
- Menunggu pengguna memeriksa hasilnya sebelum browser ditutup.

## 1. Yang perlu diinstal

- Windows 10/11
- Python 3.10 atau lebih baru: https://www.python.org/downloads/
- Google Chrome: https://www.google.com/chrome/
- Visual Studio Code (opsional): https://code.visualstudio.com/

Saat memasang Python, centang **Add Python to PATH**.

## 2. Unduh project

Klik tombol **Code → Download ZIP** pada halaman GitHub, lalu ekstrak ZIP. Atau gunakan Git:

```powershell
git clone URL_REPOSITORY
cd NAMA_FOLDER_REPOSITORY
```

Ganti `URL_REPOSITORY` dan `NAMA_FOLDER_REPOSITORY` sesuai repository kamu.

## 3. Instalasi di Windows

Buka PowerShell di dalam folder project, lalu jalankan satu per satu:

```powershell
python --version
python -m venv .venv
```

Aktifkan environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell memblokir aktivasi, jalankan perintah berikut hanya untuk sesi terminal saat ini, lalu ulangi aktivasi:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Instal library:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Selenium versi modern biasanya dapat mengelola driver Chrome secara otomatis melalui Selenium Manager. Koneksi internet mungkin diperlukan saat pertama kali dijalankan.

## 4. Buat dan periksa data dummy

Buat CSV:

```powershell
python generate_dummy.py
```

Perintah ini membuat `data_dummy.csv` berisi 160 baris data sintetis.

Validasi:

```powershell
python validate.py
```

File `data_dummy.csv` sengaja tidak dimasukkan ke GitHub karena merupakan file hasil generate. Setiap pengguna dapat membuatnya sendiri dengan perintah di atas.

## 5. Periksa struktur Google Form

Jalankan:

```powershell
python inspect_form.py
```

Masukkan URL Google Form testing milik sendiri. Browser Chrome akan terbuka. Jika perlu, selesaikan akses form di browser, lalu kembali ke terminal dan tekan ENTER. Daftar pertanyaan dan pilihan yang terdeteksi akan ditampilkan di terminal.

## 6. Uji pengisian satu baris

Pastikan `data_dummy.csv` sudah dibuat. Jalankan:

```powershell
python main.py
```

Pilih nomor baris data yang ingin diuji, misalnya `1`, kemudian masukkan URL Google Form testing milik sendiri.

Program akan mencoba mengisi jawaban pada browser. Periksa hasilnya secara manual. Program **tidak mengirim respons** dan tidak menekan tombol Kirim.

## Struktur project

```text
Bot-Google-Form/
├── main.py
├── generate_dummy.py
├── inspect_form.py
├── validate.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Troubleshooting

### `python` tidak dikenali
Pasang ulang Python dan pastikan **Add Python to PATH** dicentang. Tutup lalu buka terminal baru.

### `ModuleNotFoundError`
Pastikan virtual environment aktif (biasanya ada tulisan `(.venv)` di awal terminal), lalu jalankan:

```powershell
pip install -r requirements.txt
```

### `data_dummy.csv` tidak ditemukan
Jalankan:

```powershell
python generate_dummy.py
```

### Pertanyaan tidak ditemukan
Teks pertanyaan pada `main.py` harus sama dengan teks pada Google Form. Periksa teks yang ditampilkan oleh `inspect_form.py`, lalu sesuaikan kamus `PERTANYAAN` di `main.py`.

### Pilihan jawaban tidak ditemukan
Pastikan label pilihan pada Google Form sama dengan nilai pada data dummy. Perhatikan huruf besar/kecil, spasi, tanda baca, dan tanda hubung.

### Chrome tidak terbuka
Pastikan Google Chrome sudah terinstal dan dapat dibuka. Perbarui Python dan Selenium jika diperlukan.

## Teknologi

- Python
- Selenium
- Pandas
- Google Chrome

## Penggunaan yang bertanggung jawab

Gunakan hanya pada Google Form yang kamu miliki atau yang telah memberi izin untuk diuji. Gunakan data sintetis hanya untuk pengujian teknis, bukan sebagai jawaban responden sungguhan. Hormati privasi dan jangan menyimpan atau membagikan data pribadi.
