import json


class PromptBuilder:

    def __init__(self):

        with open(

            "prompts/system_prompt.txt",

            "r"

        ) as f:

            self.system_prompt = f.read()

    def build(

        self,

        question,

        tool_output

    ):

        prompt = f"""

SYSTEM

{self.system_prompt}

USER QUESTION

{question}

STRUCTURED DATA

{json.dumps(tool_output, indent=2)}

Provide an engineering report.
You MUST ONLY discuss values
present in the JSON.

Never infer additional buildings.

Never invent statistics.

Never mention values
that are not present.

If information is missing,
state that it is unavailable.

"""

        return prompt