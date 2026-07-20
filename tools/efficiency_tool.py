from analysis.efficiency import EfficiencyAnalyzer
from tools.base_tool import BaseTool


class EfficiencyTool(BaseTool):

    @property
    def name(self):

        return "efficiency"

    @property
    def description(self):

        return (
            "Returns buildings ranked by "
            "energy efficiency."
        )

    def run(self):

        analyzer = EfficiencyAnalyzer(self.df)

        table = analyzer.building_efficiency()

        top10 = table.head(10)

        return {

            "tool": self.name,

            "status": "success",

            "rows": len(top10),

            "data":

                top10.to_dict(

                    orient="records"

                )

        }