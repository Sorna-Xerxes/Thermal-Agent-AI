from groq import Groq
import streamlit as st


class GroqClient:

    def __init__(self):

        self.client = Groq(
            api_key=st.secrets["GROQ_API_KEY"]
        )

        self.model = st.secrets["MODEL_NAME"]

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