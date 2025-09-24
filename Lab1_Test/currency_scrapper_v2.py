import requests
import csv
import datetime
from time import sleep

def get_currency_rate(date):
    date_str = date.strftime("%Y/%m/%d")
    url = f"https://www.cbr-xml-daily.ru/archive/{date_str}/daily_json.js"
    
    try:
        sleep(0.1)
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            usd_rate = data['Valute']['USD']['Value']
            print(f"Получен курс за {date_str}: {usd_rate}")
            return (date.strftime("%Y-%m-%d"), usd_rate)
        else:
            print(f"Нет данных за {date_str}")
            return None
    except Exception as e:
        print(f"Ошибка при запросе {date_str}: {e}")
        return None

def main():
    print("Начало сбора данных...")
    
    start_date = datetime.date(1997, 1, 1)  # Теперь полный период
    end_date = datetime.date.today()
    current_date = start_date
    results = []
    
    while current_date <= end_date:
        result = get_currency_rate(current_date)
        if result:
            results.append(result)
        current_date += datetime.timedelta(days=1)
    
    try:
        with open('dataset.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['date', 'rate'])
            writer.writerows(results)
        print(f"Данные сохранены в dataset.csv. Всего записей: {len(results)}")
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")

if __name__ == "__main__":
    main()