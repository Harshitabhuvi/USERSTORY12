from datetime import datetime
from logger import logger

def is_valid_time(ts):
    try:
        datetime.fromisoformat(ts)
        return True
    except:
        return False

def validate_drivers(drivers):
    before = len(drivers)

    drivers = drivers[
        drivers["driver_id"].notna() &
        (drivers["status"] == "ACTIVE")
    ]

    after = len(drivers)
    logger.info(f"Drivers validated: {before} → {after}")

    return drivers

def validate_rides(rides, drivers):
    valid_driver_ids = set(drivers["driver_id"])

    before = len(rides)

    rides = rides[
        rides["driver_id"].isin(valid_driver_ids) &
        (rides["fare_amount"] > 0) &
        (rides["ride_status"] == "COMPLETED")
    ].copy()

    rides = rides[rides["ride_time"].apply(is_valid_time)]

    after = len(rides)
    logger.info(f"Rides validated: {before} → {after}")

    return rides