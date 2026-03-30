from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route("/performance")
def get_performance():
    data = pd.read_csv("outputs/driver_performance.csv")
    return jsonify(data.to_dict(orient="records"))

@app.route("/anomalies")
def get_anomalies():
    data = pd.read_csv("outputs/anomaly_report.csv")
    return jsonify(data.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)