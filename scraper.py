from playwright.sync_api import sync_playwright
import re

class BaseScraper:
    def __init__(self, url: str):
        self.url = url

    def clean(self, price_str: str) -> float:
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

    def get_page(self, playwright_instance):
        browser = playwright_instance.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        page = context.new_page()
        page.goto(self.url)
        return browser, page

    def cookie_btn(self, page):
        cookie_btn = page.locator('button:has-text("Zaakceptuj"), button:has-text("Zgadzam się")')
        if cookie_btn.is_visible():
            cookie_btn.click()



class XkomScraper(BaseScraper):
    def get_product_info(self) -> dict:
        browser = None
        with sync_playwright() as p:
            try:
                browser, page = self.get_page(p)
                self.cookie_btn(page)

                name = "Brak nazwy"
                correct_price = None

                heading = page.locator('h1').first
                if heading.is_visible():
                    name = heading.inner_text().strip()

                prices = page.locator('text=/\\d+.*zł/').all()
                for cena_elem in prices:
                    text = cena_elem.inner_text().strip()

                    if "-" in text or "/" in text or "od" in text:
                        continue

                    correct_price = text
                    break

                if correct_price:
                    return {
                        "name": name,
                        "price": self.clean(correct_price),
                        "url": self.url,
                        "page": 'xkom'
                    }

            except Exception as e:
                print(f"Błąd scrapera Xkom: {e}")
            finally:
                if browser:
                    browser.close()



class KomputronikScraper(BaseScraper):
    def get_product_info(self) -> dict:
        browser = None
        with sync_playwright() as p:
            try:
                browser, page = self.get_page(p)
                self.cookie_btn(page)

                name = "Brak nazwy"
                correct_price = None

                heading = page.locator('h1').first
                if heading.is_visible():
                    name = heading.inner_text().strip()

                prices = page.locator('text=/\\d+.*zł/').all()
                for cena_elem in prices:
                    text = cena_elem.inner_text().strip()

                    if "-" in text or "/" in text or "od" in text:
                        continue

                    correct_price = text
                    break

                if correct_price:
                    return {
                        "name": name,
                        "price": self.clean(correct_price),
                        "url": self.url,
                        "page": 'komputronik'
                    }

            except Exception as e:
                print(f"Błąd scrapera Komputronika: {e}")
            finally:
                if browser:
                    browser.close()