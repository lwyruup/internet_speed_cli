#  CLI  для измерения скорости скачивания


## Требования

- Python 3.10+

## Установка
```bash
git clone https://github.com/lwyruup/internet_speed_cli.git
cd internet_speed_cli
```

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Для Windows:  `.venv\Scripts\activate`.

## Запуск

```bash
python speedtest.py "https://speed.cloudflare.com/__down?bytes=10000000"
```


Запуск с таймаутом:

```bash
python speedtest.py "https://speed.cloudflare.com/__down?bytes=10000000" --timeout 120
```

## Единицы измерения

- Среднее время запроса — в секундах. 
- Общий объём — в мегабайтах. 
- Скорость скачивания — в мегабитах в секунду.


