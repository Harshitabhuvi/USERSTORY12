import unittest
import pandas as pd
from src.validator import validate_drivers, validate_rides

class TestValidator(unittest.TestCase):

    def test_invalid_driver_rejected(self):
        drivers = pd.DataFrame({
            "driver_id": [1, None],
            "status": ["ACTIVE", "ACTIVE"]
        })
        result = validate_drivers(drivers)
        self.assertEqual(len(result), 1)

    def test_blocked_driver_rejected(self):
        drivers = pd.DataFrame({
            "driver_id": [1],
            "status": ["BLOCKED"]
        })
        result = validate_drivers(drivers)
        self.assertEqual(len(result), 0)

    def test_negative_fare_ignored(self):
        drivers = pd.DataFrame({
            "driver_id": [1],
            "status": ["ACTIVE"]
        })
        rides = pd.DataFrame({
            "ride_id": [1],
            "driver_id": [1],
            "fare_amount": [-50],
            "ride_time": ["2024-01-01T10:00:00"],
            "ride_status": ["COMPLETED"]
        })
        result = validate_rides(rides, drivers)
        self.assertEqual(len(result), 0)

if __name__ == "__main__":
    unittest.main()