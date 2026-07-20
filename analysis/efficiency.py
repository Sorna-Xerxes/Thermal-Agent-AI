import pandas as pd


class EfficiencyAnalyzer:

    def __init__(self, df):
        self.df = df

    def building_efficiency(self):

        efficiency = (

            self.df

            .groupby("building_id")

            .agg({

                "meter_reading": "mean",

                "square_feet": "first",

                "primary_use": "first"

            })

            .reset_index()

        )

        efficiency["energy_per_sqft"] = (

            efficiency["meter_reading"]

            /

            efficiency["square_feet"]

        )

        efficiency = efficiency.sort_values(

            "energy_per_sqft",

            ascending=False

        )

        return efficiency