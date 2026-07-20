import pandas as pd


class AnomalyDetector:

    def __init__(self, df):

        self.df = df

    def detect_high_energy(self):

        threshold = (

            self.df["meter_reading"]

            .mean()

            +

            2 *

            self.df["meter_reading"].std()

        )

        anomalies = self.df[

            self.df["meter_reading"]

            >

            threshold

        ]

        return anomalies