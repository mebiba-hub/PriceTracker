from scraper import XkomScraper, KomputronikScraper
from database import DatabaseMenager

def main():

    db = DatabaseMenager()

    products_to_check = [
        {
            "scraper": XkomScraper,
            "url": "https://www.x-kom.pl/p/1292320-procesor-amd-ryzen-7-amd-ryzen-7-9800x3d.html"
        },
    ]

    for item in products_to_check:
        scraper_class = item["scraper"]
        url = item["url"]

        bot = scraper_class(url)
        data = bot.get_product_info()

        if data:
            db.save_price(data)

    history = db.get_price_history("Ryzen")
    for row in history:
        cena, sklep, data_pomiaru = row
        print(f"Data: {data_pomiaru} | Sklep: {sklep} | Cena: {cena} zł")


if __name__ == "__main__":
    main()