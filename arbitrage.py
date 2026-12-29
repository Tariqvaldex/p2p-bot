import requests
import os

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
MIN_PROFIT = 3  # alerte seulement si tu gagnes +3 XAF par USDT

def get_best_price(trade_type):
    url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
    payload = {
        "asset": "USDT",
        "fiat": "XAF",
        "tradeType": trade_type,
        "page": 1,
        "rows": 5,
        "payTypes": ["MTNMobileMoney"],
        "publisherType": None
    }
    r = requests.post(url, json=payload, timeout=20)
    data = r.json()["data"]
    prices = [float(x["adv"]["price"]) for x in data]
    names = [x["advertiser"]["nickName"] for x in data]
    if trade_type == "BUY":
        # Toi tu achètes : tu veux le MOINS cher
        i = prices.index(min(prices))
    else:
        # Toi tu vends : tu veux le PLUS cher
        i = prices.index(max(prices))
    return prices[i], names[i]

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": msg})

buy_price, buy_seller = get_best_price("BUY")
sell_price, sell_buyer = get_best_price("SELL")
profit = sell_price - buy_price

print(f"Achat: {buy_price} chez {buy_seller}")
print(f"Vente: {sell_price} chez {sell_buyer}")
print(f"Profit: {profit}")

if profit >= MIN_PROFIT:
    msg = f"💰 ARBITRAGE USDT/XAF\n\n🟢 Achète à {buy_price} XAF chez {buy_seller}\n🔴 Revends à {sell_price} XAF chez {sell_buyer}\n\n✅ Gain : +{profit:.2f} XAF par USDT\nSur 100 USDT = +{profit*100:.0f} XAF"
    send_telegram(msg)
else:
    print("Pas rentable, pas d'alerte")
