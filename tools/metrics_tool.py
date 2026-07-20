from analysis.metrics import BuildingMetrics
from tools.base_tool import BaseTool


class MetricsTool(BaseTool):

    @property
    def name(self):

        return "metrics"

    @property
    def description(self):

        return "Returns overall building statistics."

    def run(self):

        metrics = BuildingMetrics(self.df)

        result = {

            "total_buildings":

                metrics.total_buildings(),

            "average_temperature":

                metrics.average_temperature(),

            "average_energy":

                metrics.average_energy(),

            "total_energy":

                metrics.total_energy()

        }

        return {

            "tool": self.name,

            "status": "success",

            "data": result

        }