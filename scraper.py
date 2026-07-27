from playwright.sync_api import sync_playwright
import re

url = "https://www.x-kom.pl/p/1292320-procesor-amd-ryzen-7-amd-ryzen-7-9800x3d.html"

def clen_price(price_str: str) -> float:

    price_str = price_str.replace(",", ".")
    clean_str = re.sub(r'[^\d.]', '', price_str)

    return float(clean_str)


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(url)

    cookie_btn = page.locator('button:has-text("Zaakceptuj"), button:has-text("Zgadzam się")')
    if cookie_btn.is_visible():
        cookie_btn.click()

    ceny = page.locator('text=/\\d+.*zł/').all()

    prawidlowa_cena = None

    for cena_elem in ceny:
        tekst = cena_elem.inner_text().strip()

        if "-" in tekst:
            continue
        if "/" in tekst:
            continue
        if "od" in tekst:
            continue

        prawidlowa_cena = tekst
        break


    print(f"Znaleziona {prawidlowa_cena}")
    browser.close()

price_for_database = clen_price(prawidlowa_cena)
print(price_for_database)



