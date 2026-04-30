"""Telegram Bot module"""

import requests
import time
import logging
from config.settings import TELEGRAM_TOKEN, TELEGRAM_API_URL, BOT_POLLING_INTERVAL
from src.nba_api import NBAApiClient

logger = logging.getLogger(__name__)


class TelegramBot:
    """Telegram Bot for NBA statistics"""

    def __init__(self, token=TELEGRAM_TOKEN):
        self.token = token
        self.api_url = f"{TELEGRAM_API_URL}/bot{token}"
        self.nba_client = NBAApiClient()
        self.offset = None

    def get_updates(self):
        """Get updates from Telegram"""
        try:
            url = f"{self.api_url}/getUpdates"
            params = {"timeout": 10}
            if self.offset:
                params["offset"] = self.offset
            
            response = requests.get(url, params=params, timeout=15)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error(f"Error getting updates: {e}")
            return {"ok": False, "result": []}

    def send_message(self, chat_id, text):
        """Send message to Telegram chat"""
        try:
            url = f"{self.api_url}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": text,
                "parse_mode": "Markdown"
            }
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error(f"Error sending message: {e}")
            return {"ok": False}

    def handle_command(self, chat_id, command):
        """Handle telegram commands"""
        if command == "/start":
            self.send_message(
                chat_id, 
                "🏀 **NBA Bot v2.0**\n\n"
                "Доступные команды:\n"
                "/players - 📋 Список игроков\n"
                "/teams - 🏆 Список команд\n"
                "/games - 🎮 Недавние игры\n"
                "/stats - 📊 Статистика\n"
                "/help - 📖 Помощь"
            )
        elif command == "/help":
            self.send_message(
                chat_id,
                "**📖 NBA Bot Help**\n\n"
                "/players - получить 10 лучших игроков\n"
                "/teams - список всех NBA команд\n"
                "/games - показать последние игры\n"
                "/stats - сезонная статистика\n"
                "/start - главное меню"
            )
        elif command == "/players":
            self.show_players(chat_id)
        elif command == "/teams":
            self.show_teams(chat_id)
        elif command == "/games":
            self.show_games(chat_id)
        elif command == "/stats":
            self.show_stats(chat_id)
        else:
            self.send_message(chat_id, "❌ Неизвестная команда. Используйте /help")

    def show_players(self, chat_id):
        """Show NBA players list"""
        players_data = self.nba_client.get_mock_players()
        
        if not players_data or "data" not in players_data:
            self.send_message(chat_id, "❌ Ошибка при получении данных игроков")
            return

        message = "📋 **NBA Players:**\n\n"
        for player in players_data["data"]:
            message += f"• {player['first_name']} {player['last_name']}\n"
        
        self.send_message(chat_id, message)

    def show_teams(self, chat_id):
        """Show NBA teams list"""
        teams_data = self.get_mock_teams()
        
        if not teams_data or "data" not in teams_data:
            self.send_message(chat_id, "❌ Ошибка при получении списка команд")
            return

        message = "🏆 **NBA Teams:**\n\n"
        message += "**Eastern Conference:**\n"
        for team in teams_data["data"][:8]:
            wins = team.get("wins", 0)
            losses = team.get("losses", 0)
            message += f"• {team['name']} ({wins}W-{losses}L)\n"
        
        message += "\n**Western Conference:**\n"
        for team in teams_data["data"][8:]:
            wins = team.get("wins", 0)
            losses = team.get("losses", 0)
            message += f"• {team['name']} ({wins}W-{losses}L)\n"
        
        self.send_message(chat_id, message)

    def show_games(self, chat_id):
        """Show recent NBA games"""
        games_data = self.get_mock_games()
        
        if not games_data or "data" not in games_data:
            self.send_message(chat_id, "❌ Ошибка при получении информации об играх")
            return

        message = "🎮 **Recent NBA Games:**\n\n"
        for game in games_data["data"]:
            home = game['home_team']
            away = game['away_team']
            status = "✅ Final" if game['status'] == 'Final' else "⏱️ Live"
            message += f"{status}\n{away['name']} @ {home['name']}\n"
            message += f"{away['score']} - {home['score']}\n\n"
        
        self.send_message(chat_id, message)

    def show_stats(self, chat_id):
        """Show season statistics"""
        stats_data = self.get_mock_stats()
        
        message = "📊 **Season Statistics:**\n\n"
        message += "**Top Scorers:**\n"
        for stat in stats_data["data"][:5]:
            message += f"• {stat['player_name']}: {stat['points']:.1f} PPG\n"
        
        message += "\n**Top Passers:**\n"
        for stat in stats_data["data"][5:10]:
            message += f"• {stat['player_name']}: {stat['assists']:.1f} APG\n"
        
        message += "\n**Top Rebounders:**\n"
        for stat in stats_data["data"][10:15]:
            message += f"• {stat['player_name']}: {stat['rebounds']:.1f} RPG\n"
        
        self.send_message(chat_id, message)

    @staticmethod
    def get_mock_teams():
        """Get mock NBA teams data"""
        return {
            "data": [
                {"id": 1, "name": "Boston Celtics", "wins": 65, "losses": 17},
                {"id": 2, "name": "Miami Heat", "wins": 59, "losses": 23},
                {"id": 3, "name": "76ers", "wins": 54, "losses": 28},
                {"id": 4, "name": "Cavaliers", "wins": 51, "losses": 31},
                {"id": 5, "name": "Bucks", "wins": 49, "losses": 33},
                {"id": 6, "name": "Nets", "wins": 44, "losses": 38},
                {"id": 7, "name": "Raptors", "wins": 41, "losses": 41},
                {"id": 8, "name": "Knicks", "wins": 40, "losses": 42},
                {"id": 9, "name": "Denver Nuggets", "wins": 63, "losses": 19},
                {"id": 10, "name": "LA Lakers", "wins": 56, "losses": 26},
                {"id": 11, "name": "Phoenix Suns", "wins": 55, "losses": 27},
                {"id": 12, "name": "Golden State Warriors", "wins": 51, "losses": 31},
                {"id": 13, "name": "LA Clippers", "wins": 48, "losses": 34},
                {"id": 14, "name": "Sacramento Kings", "wins": 46, "losses": 36},
                {"id": 15, "name": "Dallas Mavericks", "wins": 43, "losses": 39},
                {"id": 16, "name": "Memphis Grizzlies", "wins": 41, "losses": 41},
            ]
        }

    @staticmethod
    def get_mock_games():
        """Get mock recent games data"""
        return {
            "data": [
                {
                    "id": 1,
                    "status": "Final",
                    "home_team": {"id": 1, "name": "Celtics", "score": 118},
                    "away_team": {"id": 9, "name": "Nuggets", "score": 115}
                },
                {
                    "id": 2,
                    "status": "Final",
                    "home_team": {"id": 10, "name": "Lakers", "score": 112},
                    "away_team": {"id": 11, "name": "Suns", "score": 108}
                },
                {
                    "id": 3,
                    "status": "Live",
                    "home_team": {"id": 2, "name": "Heat", "score": 95},
                    "away_team": {"id": 5, "name": "Bucks", "score": 89}
                },
            ]
        }

    @staticmethod
    def get_mock_stats():
        """Get mock season statistics"""
        return {
            "data": [
                {"player_name": "LeBron James", "points": 25.4, "assists": 8.1, "rebounds": 7.3},
                {"player_name": "Luka Doncic", "points": 33.9, "assists": 8.0, "rebounds": 9.2},
                {"player_name": "Giannis Antetokounmpo", "points": 30.1, "assists": 6.5, "rebounds": 11.8},
                {"player_name": "Kevin Durant", "points": 29.5, "assists": 5.2, "rebounds": 6.8},
                {"player_name": "Stephen Curry", "points": 26.4, "assists": 9.2, "rebounds": 5.1},
                {"player_name": "Nikola Jokic", "points": 24.5, "assists": 11.8, "rebounds": 10.2},
                {"player_name": "Chris Paul", "points": 9.2, "assists": 6.8, "rebounds": 3.2},
                {"player_name": "Trae Young", "points": 26.3, "assists": 10.2, "rebounds": 3.9},
                {"player_name": "Damian Lillard", "points": 24.1, "assists": 7.3, "rebounds": 4.1},
                {"player_name": "Jayson Tatum", "points": 30.1, "assists": 4.6, "rebounds": 8.9},
                {"player_name": "Draymond Green", "points": 8.5, "assists": 6.2, "rebounds": 7.1},
                {"player_name": "Anthony Davis", "points": 25.9, "assists": 2.6, "rebounds": 12.5},
                {"player_name": "Jamal Murray", "points": 20.5, "assists": 4.8, "rebounds": 3.5},
                {"player_name": "Donovan Mitchell", "points": 26.3, "assists": 4.5, "rebounds": 4.2},
                {"player_name": "De'Aaron Fox", "points": 25.5, "assists": 5.1, "rebounds": 3.8},
            ]
        }

    def run(self):
        """Run bot polling loop"""
        logger.info("NBA Bot started")
        try:
            while True:
                updates = self.get_updates()
                
                if updates.get("ok"):
                    for update in updates.get("result", []):
                        self.offset = update["update_id"] + 1
                        
                        if "message" in update:
                            chat_id = update["message"]["chat"]["id"]
                            text = update["message"].get("text", "")
                            
                            if text.startswith("/"):
                                self.handle_command(chat_id, text)
                            else:
                                self.send_message(chat_id, f"Вы написали: {text}\nИспользуйте /help для команд")
                
                time.sleep(BOT_POLLING_INTERVAL)
        except KeyboardInterrupt:
            logger.info("Bot stopped")
