from playwright.sync_api import sync_playwright
import re

url = "https://www.x-kom.pl/p/1292320-procesor-amd-ryzen-7-amd-ryzen-7-9800x3d.html"

def clen_price(price_str: str) -> float:
    if not price_str:
        print(f"Brak ciągu znaków do czyszczenia")
        return 0.0

    try:

        price_str = price_str.replace(",", ".")
        clean_str = re.sub(r'[^\d.]', '', price_str)
        return float(clean_str)

    except Exception as e:
        print(f"Błąd podczas czyszczenia ceny {e}")
        return 0.0

prawidlowa_cena = None
browser = None

with sync_playwright() as p:

    try:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)

        cookie_btn = page.locator('button:has-text("Zaakceptuj"), button:has-text("Zgadzam się")')
        if cookie_btn.is_visible():
            cookie_btn.click()

        try:

            ceny = page.locator('text=/\\d+.*zł/').all()

        except Exception as e:
            print(e)

        for cena_elem in ceny:
            tekst = cena_elem.inner_text().strip()

            if "-" in tekst or "/" in tekst or "od" in tekst:
                continue

            prawidlowa_cena = tekst
            break


        print(f"Znaleziona {prawidlowa_cena}")
        browser.close()

    except Exception as e:
        print(f"Błąd scrapera {e}")

    finally:
        if browser:
            browser.close()

if prawidlowa_cena:
    price_for_database = clen_price(prawidlowa_cena)
    print(f"Cena do bazy: {price_for_database}")
else:
    print("Nie udało się pobrać ceny.")


