from loader import load_drivers, load_rides
from validator import validate_drivers, validate_rides
from anomaly_engine import detect_anomalies
from performance_engine import calculate_driver_performance
from logger import logger

logger.info("🚀 Pipeline started")
drivers = load_drivers("data/drivers.csv")
rides = load_rides("data/rides.csv")

valid_drivers = validate_drivers(drivers)
valid_rides = validate_rides(rides, valid_drivers)

flagged_rides = detect_anomalies(valid_rides)
performance = calculate_driver_performance(flagged_rides)

flagged_rides.to_csv("outputs/anomaly_report.csv", index=False)
performance.to_csv("outputs/driver_performance.csv", index=False)
from visualizer import plot_driver_earnings, plot_anomalies

plot_driver_earnings(performance)
plot_anomalies(flagged_rides)

logger.info("✅ Outputs saved successfully")
logger.info("🏁 Pipeline completed")