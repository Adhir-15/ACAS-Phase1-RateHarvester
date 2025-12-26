import unittest
from code.core.config_manager import ConfigManager

class TestConfigManager(unittest.TestCase):

    def test_parse_input(self):
        self.assertEqual(ConfigManager.parse_input("USD,ZAR"), ["USD", "ZAR"])
        self.assertEqual(ConfigManager.parse_input(" USD , ZAR "), ["USD", "ZAR"])
        self.assertEqual(ConfigManager.parse_input(""), [])
        self.assertEqual(ConfigManager.parse_input("USD"), ["USD"])

    def test_generate_pairs(self):
        pairs = ConfigManager.generate_pairs(["USD"])
        self.assertIsInstance(pairs, list)
        self.assertGreater(len(pairs), 0)

        # Check that the correct pairs are generated for USD
        pair_symbols = [p['api_symbol'] for p in pairs]
        self.assertIn("EUR/USD", pair_symbols)
        self.assertIn("GBP/USD", pair_symbols)

if __name__ == '__main__':
    unittest.main()
