class SummaryGenerator:

    def __init__(self, df):

        self.df = df

    def generate(self):

        summary = {}

        summary["Buildings"] = self.df["building_id"].nunique()

        summary["Average Temperature"] = round(

            self.df["air_temperature"].mean(),

            2

        )

        summary["Average Energy"] = round(

            self.df["meter_reading"].mean(),

            2

        )

        summary["Maximum Energy"] = round(

            self.df["meter_reading"].max(),

            2

        )

        return summary