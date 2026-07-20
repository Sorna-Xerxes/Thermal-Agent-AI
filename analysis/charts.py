import plotly.express as px


class Charts:

    def __init__(self, df):

        self.df = df

    def energy_by_building_type(self):

        avg = (

            self.df

            .groupby("primary_use")["meter_reading"]

            .mean()

            .reset_index()

        )

        return px.bar(

            avg,

            x="primary_use",

            y="meter_reading",

            title="Average Energy by Building Type"

        )

    def temperature_distribution(self):

        return px.histogram(

            self.df,

            x="air_temperature",

            nbins=40,

            title="Outdoor Temperature"

        )

    def hourly_energy(self):

        hourly = (

            self.df

            .groupby("hour")["meter_reading"]

            .mean()

            .reset_index()

        )

        return px.line(

            hourly,

            x="hour",

            y="meter_reading",

            markers=True,

            title="Hourly Energy Consumption"

        )