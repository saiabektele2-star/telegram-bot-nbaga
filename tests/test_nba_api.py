"""Tests for NBA API module"""

import unittest
from src.nba_api import NBAApiClient


class TestNBAApiClient(unittest.TestCase):
    """Test cases for NBAApiClient"""

    def setUp(self):
        self.client = NBAApiClient()

    def test_get_mock_players(self):
        """Test getting mock players data"""
        data = self.client.get_mock_players()
        self.assertIsNotNone(data)
        self.assertIn("data", data)
        self.assertGreater(len(data["data"]), 0)

    def test_mock_player_structure(self):
        """Test mock player data structure"""
        data = self.client.get_mock_players()
        player = data["data"][0]
        
        self.assertIn("id", player)
        self.assertIn("first_name", player)
        self.assertIn("last_name", player)


if __name__ == "__main__":
    unittest.main()
