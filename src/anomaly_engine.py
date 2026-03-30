import pandas as pd
from logger import logger

def detect_anomalies(rides):
    rides = rides.copy()

    rides["ride_time"] = pd.to_datetime(rides["ride_time"])
    rides = rides.sort_values(["driver_id", "ride_time"])

    rides["high_fare_flag"] = rides["fare_amount"] > 500
    rides["rapid_ride_flag"] = False

    for driver_id, group in rides.groupby("driver_id"):
        group = group.sort_values("ride_time")

        times = group["ride_time"].tolist()
        indices = group.index.tolist()

        for i in range(len(times)):
            count = 1
            j = i + 1

            while j < len(times) and (times[j] - times[i]) <= pd.Timedelta(minutes=2):
                count += 1
                j += 1

            if count > 2:
                rides.loc[indices[i:j], "rapid_ride_flag"] = True

    high_fare_count = rides["high_fare_flag"].sum()
    rapid_count = rides["rapid_ride_flag"].sum()

    logger.info(f"High fare anomalies: {high_fare_count}")
    logger.info(f"Rapid ride anomalies: {rapid_count}")

    return rides