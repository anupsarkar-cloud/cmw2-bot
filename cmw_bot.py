import requests, time, os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
DELTA_BASE = "https://api.india.delta.exchange"

SYMBOLS = ["BTCUSD", "ETHUSD", "HYPEUSD", "SOLUSD", "ONDOUSD"] # add more later

def send_alert(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML"})

def scan():
    while True:
        for s in SYMBOLS:
            try:
                r = requests.get(f"{DELTA_BASE}/v2/tickers/{s}", timeout=10).json()
                change = float(r["result"]["change_24h"])
                if change > 3: # Example CMW2 rule
                    send_alert(f"🔥 <b>{s}</b>\n24h: {change:.2f}%\nRule 13 Hit")
            except: pass
        time.sleep(1800) # 30 min

if __name__ == "__main__":
    send_alert("✅ CMW2 Bot Started on Render")
    scan()