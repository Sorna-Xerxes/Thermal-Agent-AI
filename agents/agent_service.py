from agents.planner_agent import PlannerAgent
from llm.report_generator import ReportGenerator


class AgentService:
    """
    Orchestrates the complete AI workflow.
    """

    def __init__(self, registry):
        self.planner = PlannerAgent(registry)
        self.report_generator = ReportGenerator()

    def ask(self, question):

        planner_output = self.planner.run(question)

        answer = self.report_generator.generate(
            question,
            planner_output
        )

        return {
            "planner_output": planner_output,
            "answer": answer
        }