import logging
import os

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

log_file = "logs/app.log"

# ✅ Clear previous logs
with open(log_file, "w"):
    pass

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger()