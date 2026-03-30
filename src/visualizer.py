import pandas as pd
import matplotlib.pyplot as plt

def plot_driver_earnings(performance):
    plt.figure()
    plt.bar(performance["driver_id"], performance["total_earnings"])
    plt.xlabel("Driver ID")
    plt.ylabel("Total Earnings")
    plt.title("Driver Earnings")
    plt.tight_layout()
    plt.show()

def plot_anomalies(rides):
    anomaly_counts = rides[["high_fare_flag", "rapid_ride_flag"]].sum()

    plt.figure()
    anomaly_counts.plot(kind="bar")
    plt.title("Anomaly Counts")
    plt.ylabel("Count")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()