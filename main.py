import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CSV_FILE = "data_dummy.csv"

PERTANYAAN = {
    "usia": "Berapa usia Anda?",
    "gender": "Apa jenis kelamin Anda?",
    "jam_smartphone": "Dalam rata-rata sehari, berapa jam Anda menggunakan smartphone?",
    "menit_sebelum_tidur": "Dalam rata-rata sehari, berapa menit Anda menggunakan smartphone sebelum tidur?",
    "hari_sebelum_tidur": "Berapa hari dalam seminggu Anda menggunakan smartphone sebelum tidur?",
    "jam_tidur": "Dalam rata-rata sehari, berapa jam Anda tidur pada malam hari?",
    "kualitas_tidur": "Bagaimana Anda menilai kualitas tidur selama satu bulan terakhir?",
    "mengantuk": "Seberapa sering Anda merasa mengantuk pada siang hari?",
    "gangguan_tidur": "Apakah Anda merasa penggunaan smartphone sebelum tidur mengganggu tidur Anda?"
}

PILIHAN = {"gender", "kualitas_tidur", "mengantuk", "gangguan_tidur"}

def cari_pertanyaan(driver, teks):
    for item in driver.find_elements(By.CSS_SELECTOR, 'div[role="listitem"]'):
        if teks in item.text:
            return item
    raise RuntimeError(f"Pertanyaan tidak ditemukan: {teks}")

def isi_form(driver, row):
    for kolom, teks in PERTANYAAN.items():
        item = cari_pertanyaan(driver, teks)
        jawaban = str(row[kolom])

        if kolom in PILIHAN:
            encontrado = False
            for pilihan in item.find_elements(By.CSS_SELECTOR, '[role="radio"]'):
                label = pilihan.get_attribute("aria-label") or pilihan.text
                if label.strip() == jawaban:
                    pilihan.click()
                    encontrado = True
                    break
            if not encontrado:
                raise RuntimeError(f"Pilihan '{jawaban}' tidak ditemukan untuk: {teks}")
        else:
            field = item.find_element(By.CSS_SELECTOR, 'input[type="text"]')
            field.clear()
            field.send_keys(jawaban)

def main():
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        raise SystemExit("data_dummy.csv tidak ditemukan. Jalankan python generate_dummy.py")

    if df.empty:
        raise SystemExit("data_dummy.csv kosong.")

    nomor = input(f"Pilih nomor baris yang akan diuji (1-{len(df)}): ").strip()
    if not nomor.isdigit() or not 1 <= int(nomor) <= len(df):
        raise SystemExit("Nomor baris tidak valid.")
    row = df.iloc[int(nomor) - 1]

    url = input("Masukkan URL Google Form TESTING milik sendiri: ").strip()
    if not url.startswith(("https://docs.google.com/forms/", "https://forms.gle/")):
        raise SystemExit("URL bukan URL Google Form yang dikenali.")

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div[role="listitem"]')))
        isi_form(driver, row)
        print("\nPengisian uji selesai. Periksa jawaban di browser.")
        print("Program TIDAK menekan tombol Kirim dan TIDAK mengirim respons.")
        input("Tekan ENTER untuk menutup browser...")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
