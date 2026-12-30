from selenium import webdriver
from selenium.webdriver.common.by import By

url = input("Masukkan URL Google Form testing: ").strip()
if not url.startswith(("https://docs.google.com/forms/", "https://forms.gle/")):
    raise SystemExit("URL bukan URL Google Form yang dikenali.")

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    driver.get(url)
    input("Jika perlu, selesaikan akses/login di Chrome, lalu tekan ENTER...")

    print("\n=== DAFTAR PERTANYAAN ===")
    items = driver.find_elements(By.CSS_SELECTOR, 'div[role="listitem"]')

    for i, item in enumerate(items, 1):
        print(f"\nPertanyaan {i}:")
        print(item.text)
        for radio in item.find_elements(By.CSS_SELECTOR, '[role="radio"]'):
            print("Pilihan:", radio.get_attribute("aria-label") or radio.text)

    print("\nJumlah blok pertanyaan ditemukan:", len(items))
finally:
    driver.quit()
