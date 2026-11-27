import os
import requests
import time

TOKEN = os.environ.get("TELEGRAM_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"

def get_price():
    try:
        r = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT", timeout=10)
        return float(r.json()["price"])
    except:
        return None

def send(chat_id, text):
    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": text})

def main():
    offset = None
    print("Bot encendido...")
    while True:
        try:
            r = requests.get(f"{API}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=35)
            updates = r.json().get("result", [])
            for u in updates:
                offset = u["update_id"] + 1
                msg = u.get("message", {})
                chat_id = msg.get("chat", {}).get("id")
                text = msg.get("text", "")
                if not chat_id:
                    continue
                if text == "/start":
                    send(chat_id, "Hola! Soy tu bot de BTC. Escribe /precio para ver el precio de Bitcoin.")
                elif text == "/precio":
                    price = get_price()
                    if price:
                        send(chat_id, f"Precio BTC: ${price:,.2f}")
                    else:
                        send(chat_id, "No pude obtener el precio ahora.")
            time.sleep(1)
        except Exception as e:
            print(e)
            time.sleep(5)

if __name__ == "__main__":
    main()
