"""
Laboratory work: Automatic data collection. Web-scraping.
"""

import requests
import csv
import datetime
from time import sleep


class CurrencyScraper:
    """Class for currency data collection."""
    
    def __init__(self):
        self.base_url = "https://www.cbr-xml-daily.ru/archive"
    
    def get_currency_rate(self, date):
        """Get the dollar exchange rate for a specific date."""
        date_str = date.strftime("%Y/%m/%d")
        url = f"{self.base_url}/{date_str}/daily_json.js"
        
        try:
            sleep(0.1)
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                usd_rate = data['Valute']['USD']['Value']
                return (date.strftime("%Y-%m-%d"), usd_rate)
            return None
        except Exception as e:
            print(f"Error for {date_str}: {e}")
            return None
    
    def scrape_data(self):
        """The main method of data collection."""
        print("Data collection begins...")
        
        start_date = datetime.date(1997, 1, 1)
        end_date = datetime.date.today()
        current_date = start_date
        results = []
        
        while current_date <= end_date:
            result = self.get_currency_rate(current_date)
            if result:
                results.append(result)
            current_date += datetime.timedelta(days=1)
        
        return results
    
    def save_to_csv(self, data, filename="dataset.csv"):
        """Save data to a CSV-file."""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['date', 'rate'])
                writer.writerows(data)
            print(f"Data has been saved to {filename}")
        except Exception as e:
            print(f"Saving error: {e}")


def main():
    """The main function of the program."""
    scraper = CurrencyScraper()
    currency_data = scraper.scrape_data()
    
    if currency_data:
        scraper.save_to_csv(currency_data)
        print(f"Successfully colledted {len(currency_data)} entries")
    else:
        print("Data collection failed")


if __name__ == "__main__":
    main()