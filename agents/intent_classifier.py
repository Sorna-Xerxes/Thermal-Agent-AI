import re


class IntentClassifier:
    """
    Maps a question to one or more tools.
    """

    def __init__(self):

        self.intent_map = {

            "metrics": [
                "temperature",
                "average",
                "building",
                "statistics",
                "metrics",
                "total"
            ],

            "efficiency": [
                "efficient",
                "efficiency",
                "heat loss",
                "rank",
                "highest energy",
                "least efficient",
                "temperature"

            ],

            "anomaly": [
                "anomaly",
                "abnormal",
                "outlier",
                "spike",
                "high energy"
            ],

            "summary": [
                "summary",
                "overview",
                "report",
                "describe"
            ]

        }

    def classify(self, question):

        question = question.lower()

        selected_tools = []

        for tool, keywords in self.intent_map.items():

            for keyword in keywords:

                if re.search(keyword, question):

                    selected_tools.append(tool)

                    break

        if not selected_tools:

            selected_tools.append("summary")

        return selected_tools