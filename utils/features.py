import numpy as np


def engineer_features(df):

    df["hour"] = df["timestamp"].dt.hour

    df["day"] = df["timestamp"].dt.day

    df["month"] = df["timestamp"].dt.month

    df["weekday"] = df["timestamp"].dt.day_name()

    df["weekend"] = df["weekday"].isin(

        ["Saturday", "Sunday"]

    )

    df["energy_per_sqft"] = (

        df["meter_reading"]

        /

        df["square_feet"]

    )

    df["energy_per_sqft"] = (

        df["energy_per_sqft"]

        .replace(np.inf, np.nan)

        .fillna(0)

    )

    return df