from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
import os
import requests

PROVIDER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3.5-super-vl:free"
API_KEY = os.getenv("OPENROUTER_API_KEY")

class RAGBase:

    def __init__(
        self,
        index,
        instructions,
        model="nvidia/nemotron-3.5-super-vl:free"
    ):
        self.index = index
        self.instructions = instructions
        self.model = model


    def build_context(self, search_results):
        lines = []

        for employee in search_results:
            lines.append(employee["name"])
            lines.append("field: " + employee["field"])
            lines.append("skills: " + employee["skills"])
            lines.append("joined_at: " + employee["joined_at"])
            lines.append("")

        return "\n".join(lines).strip()

    def build_prompt(self, question, context):
        return f"""
Question:
{question}

Context:
{context}
        """

    def search_results(self, question):
        return self.index.search(
            question,
            boost_dict={"name": 2.0},
            num_results=10
        )

    def final_prompt(self, question):
        context = self.build_context(self.search_results(question))
        prompt =  self.build_prompt(question, context)
        return prompt.strip()

    def build_message_history(self, user_prompt):
        return [
            {"role": "developer", "content": self.instructions},
            {"role": "user", "content": self.final_prompt(user_prompt)}
        ]

    def llm(self, message_history):
        payload = {
            "model": self.model,
            "messages": message_history,
        }
        headers = {"authorization": f"bearer {API_KEY}"}
        response = requests.post( PROVIDER_URL, headers=headers, json=payload, timeout=10 )
        return response.json()['choices'][0]['message']['content']

    def ask(self, query):
        prompt = self.final_prompt(query)
        answer = self.llm(self.build_message_history(query))
        return answer
