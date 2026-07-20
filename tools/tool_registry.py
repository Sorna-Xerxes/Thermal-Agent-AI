from tools.metrics_tool import MetricsTool
from tools.efficiency_tool import EfficiencyTool
from tools.anomaly_tool import AnomalyTool
from tools.summary_tool import SummaryTool


class ToolRegistry:

    def __init__(self, dataframe):

        self.tools = {

            "metrics":

                MetricsTool(dataframe),

            "efficiency":

                EfficiencyTool(dataframe),

            "anomaly":

                AnomalyTool(dataframe),

            "summary":

                SummaryTool(dataframe)

        }

    def get_tool(self, name):

        return self.tools.get(name)

    def list_tools(self):

        return list(self.tools.keys())