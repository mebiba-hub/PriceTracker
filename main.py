from scraper import XkomScraper

def main():
    link = "https://www.x-kom.pl/p/1292320-procesor-amd-ryzen-7-amd-ryzen-7-9800x3d.html"

    scraper = XkomScraper(link)
    price, name = scraper.get_price()

    print(f"{name}: {price}zł")

if __name__ == "__main__":
    main()