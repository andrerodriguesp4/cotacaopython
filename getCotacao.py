import requests


def getCotacao():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    res = requests.get(url)
    data = res.json()
    value = data["USDBRL"]["bid"]
    return float(value)