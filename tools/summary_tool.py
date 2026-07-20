from analysis.summary import SummaryGenerator
from tools.base_tool import BaseTool


class SummaryTool(BaseTool):

    @property
    def name(self):

        return "summary"

    @property
    def description(self):

        return (
            "Returns a dataset summary."
        )

    def run(self):

        summary = SummaryGenerator(

            self.df

        )

        return {

            "tool": self.name,

            "status": "success",

            "data":

                summary.generate()

        }