import unittest
import pandas as pd
from code.core.data_serializer import DataSerializer

class TestDataSerializer(unittest.TestCase):

    def setUp(self):
        self.serializer = DataSerializer()

    def test_parse_api_response_timeseries(self):
        api_data = {
            "values": [
                {"datetime": "2024-01-01", "close": "1.2"},
                {"datetime": "2024-01-02", "close": "1.3"}
            ]
        }
        df = self.serializer._parse_api_response(api_data)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(len(df), 2)
        self.assertIn("Rate", df.columns)
        self.assertIn("Rate Date", df.columns)

    def test_parse_api_response_single_rate(self):
        api_data = {"rate": "1.2", "timestamp": 1672531200}
        df = self.serializer._parse_api_response(api_data)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(len(df), 1)
        self.assertEqual(df.iloc[0]["Rate"], 1.2)

if __name__ == '__main__':
    unittest.main()
