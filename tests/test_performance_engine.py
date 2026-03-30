import unittest
import pandas as pd
from src.performance_engine import calculate_driver_performance

class TestPerformanceEngine(unittest.TestCase):

    def test_driver_earnings_calculation(self):
        rides = pd.DataFrame({
            "ride_id": [1, 2],
            "driver_id": [1, 1],
            "fare_amount": [100, 200]
        })
        report = calculate_driver_performance(rides)
        self.assertEqual(report.iloc[0]["total_earnings"], 300)

if __name__ == "__main__":
    unittest.main()