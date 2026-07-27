from scraper import XkomScraper, KomputronikScraper


def main():
        # Test X-Kom
        xkom = XkomScraper("https://www.x-kom.pl/p/1292320-procesor-amd-ryzen-7-amd-ryzen-7-9800x3d.html")
        print(xkom.get_product_info())

        # Test Komputronik
        komputronik = KomputronikScraper("https://www.komputronik.pl/product/970363/karta-graficzna-asus-geforce-rtx-5070-dual-oc-12gb-dlss-4.html")
        print(komputronik.get_product_info())

if __name__ == "__main__":
    main()