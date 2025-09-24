import requests
import csv
import datetime
from time import sleep

def get_currency_rate(date):
    date_str = date.strftime("%Y/%m/%d")
    url = f"https://www.cbr-xml-daily.ru/archive/{date_str}/daily_json.js"
    
    try:
        sleep(0.1)
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            usd_rate = data['Valute']['USD']['Value']
            return (date.strftime("%Y-%m-%d"), usd_rate)
        return None
    except:
        return None

def main():
    start_date = datetime.date(2020, 1, 1)  # Start from 2020 for the test
    end_date = datetime.date.today()
    current_date = start_date
    results = []
    
    while current_date <= end_date:
        result = get_currency_rate(current_date)
        if result:
            results.append(result)
        current_date += datetime.timedelta(days=1)
    
    with open('dataset.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['date', 'rate'])
        writer.writerows(results)
    
    print("Данные сохранены в dataset.csv")

if __name__ == "__main__":
    main()
