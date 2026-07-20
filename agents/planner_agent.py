from agents.intent_classifier import IntentClassifier
from agents.execution_engine import ExecutionEngine
from agents.response_formatter import ResponseFormatter


class PlannerAgent:

    def __init__(self, registry):

        self.classifier = IntentClassifier()

        self.engine = ExecutionEngine(

            registry

        )

    def run(self, question):

        tools = self.classifier.classify(

            question

        )

        results = self.engine.execute(

            tools

        )

        return ResponseFormatter.format(

            question,

            results

        )