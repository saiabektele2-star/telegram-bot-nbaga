"""NBA API module for fetching basketball statistics"""

import requests
from config.settings import NBA_API_BASE_URL, NBA_API_KEY, BASKETBALL_API_VERSION


class NBAApiClient:
    """Client for interacting with NBA API"""

    def __init__(self, base_url=NBA_API_BASE_URL, api_key=NBA_API_KEY):
        self.base_url = f"{base_url}/{BASKETBALL_API_VERSION}"
        self.api_key = api_key
        self.session = requests.Session()
        self.headers = {
            "Authorization": f"Bearer {api_key}"
        }

    def get_players(self, page=1, per_page=10):
        """
        Get list of NBA players
        
        Args:
            page (int): Page number
            per_page (int): Players per page
            
        Returns:
            dict: Players data or None if error
        """
        try:
            url = f"{self.base_url}/players"
            params = {
                "page": page, 
                "per_page": per_page,
                "apikey": self.api_key
            }
            response = self.session.get(url, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching players: {e}")
            return None

    def get_teams(self):
        """
        Get list of NBA teams
        
        Returns:
            dict: Teams data or None if error
        """
        try:
            url = f"{self.base_url}/teams"
            params = {"apikey": self.api_key}
            response = self.session.get(url, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching teams: {e}")
            return None

    def get_games(self, per_page=10):
        """
        Get recent NBA games
        
        Args:
            per_page (int): Number of games to return
            
        Returns:
            dict: Games data or None if error
        """
        try:
            url = f"{self.base_url}/games"
            params = {
                "per_page": per_page,
                "apikey": self.api_key
            }
            response = self.session.get(url, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching games: {e}")
            return None

    def get_standings(self):
        """
        Get NBA season standings
        
        Returns:
            dict: Standings data or None if error
        """
        try:
            url = f"{self.base_url}/season_averages"
            params = {"apikey": self.api_key}
            response = self.session.get(url, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching standings: {e}")
            return None

    def get_mock_players(self):
        """Get mock NBA players data for demo"""
        return {
            "data": [
                {"id": 1, "first_name": "LeBron", "last_name": "James", "team_id": 1},
                {"id": 2, "first_name": "Stephen", "last_name": "Curry", "team_id": 2},
                {"id": 3, "first_name": "Kevin", "last_name": "Durant", "team_id": 3},
            ]
        }
