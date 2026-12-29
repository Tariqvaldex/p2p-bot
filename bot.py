import requests, os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = "5689064070"

def send(msg):
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": msg})

def prix_momo(trade):
    url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
    data = {"fiat":"XAF","page":1,"rows":10,"tradeType":trade,"asset":"USDT","countries":[],"proMerchantAds":False,"publisherType":None,"payTypes":[],"classifies":["mass","profession"]}
    r = requests.post(url, json=data, headers={"Content-Type":"application/json"}).json()
    for item in r['data']:
        adv = item['adv']
        methods = [m['tradeMethodName'].lower() for m in adv.get('tradeMethods', [])]
        if any("momo" in m or "mtn" in m for m in methods):
            return float(adv['price']), item['advertiser']['nickName']
    return None, None

pv, nom_v = prix_momo("SELL")
pa, nom_a = prix_momo("BUY")
print(f"Vendeur: {pv} | Acheteur: {pa}")
if pv and (pv >= 647 or pv <= 642):
    send(f"🔥 VENDEUR MoMo à {pv} XAF : {nom_v}")
if pa and (pa >= 647 or pa <= 642):
    send(f"💰 ACHETEUR MoMo à {pa} XAF : {nom_a}")
