import requests, os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = "5689064070"

def send(msg):
    r = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": msg})
    print("Telegram:", r.status_code, r.text[:200])

def prix_momo(trade):
    url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
    data = {"fiat":"XAF","page":1,"rows":20,"tradeType":trade,"asset":"USDT","countries":[],"proMerchantAds":False,"publisherType":None,"payTypes":[],"classifies":["mass","profession"]}
    r = requests.post(url, json=data, headers={"Content-Type":"application/json"}).json()
    print(trade, "total:", len(r.get('data', [])))
    for item in r.get('data', []):
        adv = item['adv']
        pays = [p['identifier'] for p in adv.get('tradeMethods', [])]
        print(trade, adv['price'], pays, item['advertiser']['nickName'])
        if any('MoMo' in p or 'MTN' in p or 'MOMO' in p for p in pays):
            return float(adv['price']), item['advertiser']['nickName']
    return None, None

pv, nom_v = prix_momo("SELL")
pa, nom_a = prix_momo("BUY")
print(f"Vendeur: {pv} | Acheteur: {pa}")
if pv and (pv >= 647 or pv <= 642):
    send(f"🔥 VENDEUR MoMo à {pv} XAF : {nom_v}")
if pa and (pa >= 647 or pa <= 642):
    send(f"💰 ACHETEUR MoMo à {pa} XAF : {nom_a}")
