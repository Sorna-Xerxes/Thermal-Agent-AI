import pandas as pd


class DataProcessor:

    def __init__(self, train, weather, metadata):

        self.train = train

        self.weather = weather

        self.metadata = metadata

    def clean(self):

        self.train["timestamp"] = pd.to_datetime(
            self.train["timestamp"]
        )

        self.weather["timestamp"] = pd.to_datetime(
            self.weather["timestamp"]
        )

        weather_columns = [

            "air_temperature",

            "cloud_coverage",

            "dew_temperature",

            "precip_depth_1_hr",

            "sea_level_pressure",

            "wind_direction",

            "wind_speed"

        ]

        for col in weather_columns:

            if col in self.weather.columns:

                self.weather[col] = (

                    self.weather[col]

                    .fillna(

                        self.weather[col].median()

                    )

                )

    def merge(self):

        df = self.train.merge(

            self.metadata,

            on="building_id",

            how="left"

        )

        df = df.merge(

            self.weather,

            on=["site_id", "timestamp"],

            how="left"

        )

        return df