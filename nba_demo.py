import requests
import time

# Telegram Bot Token
TELEGRAM_TOKEN = "8606689063:AAGnIoqSTSkVO1DL8Gq4CWuDyPmB_ZkqECs"
TELEGRAM_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

# NBA API (using nba_api library for simplicity, but demonstrating HTTP via requests)
# Since balldontlie requires key, using mock or alternative
# For demo, using a free API or mock

def get_nba_players():
    """Mock NBA players data (since API requires key)"""
    # In real, use requests to https://www.balldontlie.io/api/v1/players
    # But for demo, return mock data
    return [
        {"name": "LeBron James", "team": "Lakers"},
        {"name": "Stephen Curry", "team": "Warriors"},
        {"name": "Kevin Durant", "team": "Suns"}
    ]

def send_message(chat_id, text):
    """Send message via Telegram API"""
    url = f"{TELEGRAM_URL}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text
    }
    response = requests.post(url, json=payload)
    return response.json()

def get_updates(offset=None):
    """Get updates from Telegram"""
    url = f"{TELEGRAM_URL}/getUpdates"
    params = {"offset": offset} if offset else {}
    response = requests.get(url, params=params)
    return response.json()

def main():
    print("NBA Telegram Bot запущен...")
    offset = None
    while True:
        updates = get_updates(offset)
        if updates.get("ok"):
            for update in updates["result"]:
                offset = update["update_id"] + 1
                if "message" in update:
                    chat_id = update["message"]["chat"]["id"]
                    text = update["message"]["text"]
                    if text == "/players":
                        players = get_nba_players()
                        message = "NBA Players:\n" + "\n".join([f"- {p['name']} ({p['team']})" for p in players])
                        send_message(chat_id, message)
                    else:
                        send_message(chat_id, "Отправьте /players для списка игроков")
        time.sleep(1)

if __name__ == "__main__":
    main()