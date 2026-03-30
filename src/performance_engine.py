from logger import logger

def calculate_driver_performance(rides):
    result = rides.groupby("driver_id").agg(
        total_rides=("ride_id", "count"),
        total_earnings=("fare_amount", "sum")
    ).reset_index()

    logger.info("Driver performance calculated")

    return result