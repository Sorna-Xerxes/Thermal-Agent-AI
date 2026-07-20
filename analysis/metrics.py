import pandas as pd


class BuildingMetrics:

    def __init__(self, df):
        self.df = df

    def total_buildings(self):
        return self.df["building_id"].nunique()

    def average_temperature(self):
        return round(
            self.df["air_temperature"].mean(),
            2
        )

    def average_energy(self):
        return round(
            self.df["meter_reading"].mean(),
            2
        )

    def total_energy(self):
        return round(
            self.df["meter_reading"].sum(),
            2
        )