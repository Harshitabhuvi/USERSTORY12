import pandas as pd
from logger import logger

def load_drivers(path):
    logger.info(f"Loading drivers from {path}")
    df = pd.read_csv(path)
    logger.info(f"{len(df)} driver records loaded")
    return df

def load_rides(path):
    logger.info(f"Loading rides from {path}")
    df = pd.read_csv(path)
    logger.info(f"{len(df)} ride records loaded")
    return df