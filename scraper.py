from playwright.sync_api import sync_playwright
import re


class PriceCleaner:
    @staticmethod
    def clean(price_str: str) -> float:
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


class XkomScraper:
    def __init__(self, url: str):
        self.url = url

    def get_price(self) -> float:
        with sync_playwright() as p:

            try:

                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(self.url)

                cookie_btn = page.locator('button:has-text("Zaakceptuj"), button:has-text("Zgadzam się")')
                if cookie_btn.is_visible():
                    cookie_btn.click()

                try:

                    heading = page.locator('h1').first
                    name = heading.inner_text().strip()
                    prices = page.locator('text=/\\d+.*zł/').all()

                except Exception as e:
                    print(e)

                for cena_elem in prices:
                    text = cena_elem.inner_text().strip()

                    if "-" in text or "/" in text or "od" in text:
                        continue

                    correct_price = text
                    break


                if correct_price:
                    return PriceCleaner.clean(correct_price), name

            except Exception as e:
                print(f"Błąd scrapera {e}")

            finally:
                if browser:
                    browser.close()