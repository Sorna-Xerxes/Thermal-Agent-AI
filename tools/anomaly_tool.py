from analysis.anomalies import AnomalyDetector
from tools.base_tool import BaseTool


class AnomalyTool(BaseTool):

    @property
    def name(self):

        return "anomaly"

    @property
    def description(self):

        return (
            "Detects unusually high "
            "energy consumption."
        )

    def run(self):

        detector = AnomalyDetector(

            self.df

        )

        anomalies = detector.detect_high_energy()

        anomalies = anomalies.head(20)

        return {

            "tool": self.name,

            "status": "success",

            "rows": len(anomalies),

            "data":

                anomalies.to_dict(

                    orient="records"

                )

        }