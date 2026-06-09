from Kontoversteher.PromptManager import PromptManager
from ollama import chat

class Classierfier:
    sysprompt: str

    def __init__(self):
        self.sysprompt = PromptManager.get_system_prompt()


    def classify(self, issuer, use):
        response = chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "system",
                    "content": self.sysprompt,
                },
                {
                    "role": "user",
                    "content": issuer + " " + use
                }
            ]
        )

        return response["message"]["content"]