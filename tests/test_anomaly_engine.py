import unittest
import pandas as pd
from src.anomaly_engine import detect_anomalies

class TestAnomalyEngine(unittest.TestCase):

    def test_high_fare_flag(self):
        rides = pd.DataFrame({
            "ride_id": [1],
            "driver_id": [1],
            "fare_amount": [600],
            "ride_time": ["2024-01-01T10:00:00"]
        })
        result = detect_anomalies(rides)
        self.assertTrue(result.iloc[0]["high_fare_flag"])

    def test_rapid_rides_flag(self):
        rides = pd.DataFrame({
            "ride_id": [1, 2, 3],
            "driver_id": [1, 1, 1],
            "fare_amount": [100, 120, 130],
            "ride_time": [
                "2024-01-01T10:00:00",
                "2024-01-01T10:01:00",
                "2024-01-01T10:02:00"
            ]
        })
        result = detect_anomalies(rides)
        self.assertTrue(result["rapid_ride_flag"].any())

if __name__ == "__main__":
    unittest.main()