from llm.prompt_builder import PromptBuilder
from llm.groq_client import GroqClient


class ReportGenerator:

    def __init__(self):

        self.builder = PromptBuilder()

        self.client = GroqClient()

    def generate(

        self,

        question,

        planner_output

    ):

        prompt = self.builder.build(

            question,

            planner_output

        )

        answer = self.client.generate(

            prompt

        )

        return answer