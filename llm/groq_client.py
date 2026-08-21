from groq import Groq
import os


class GroqClient:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")
        model_name = os.getenv("MODEL_NAME")

        if not api_key:
            raise ValueError("GROQ_API_KEY is not set")

        if not model_name:
            raise ValueError("MODEL_NAME is not set")

        self.client = Groq(
            api_key=api_key
        )

        self.model = model_name

    def generate(self, prompt):

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[

                {
                    "role": "system",
                    "content": "You are an experienced Building Energy Engineer."
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.2,

            max_tokens=1000

        )

        return response.choices[0].message.content