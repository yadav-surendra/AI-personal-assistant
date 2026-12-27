
import ollama

from backend.config import (
    OLLAMA_BASE_URL,
    MODEL_NAME
)


class LocalLLM:

    def __init__(self):
        self.client = ollama.Client(
            host=OLLAMA_BASE_URL
        )
        self.model = MODEL_NAME

    def generate_response(self, message: str):

        response = self.client.chat(
            model=self.model,

            messages=[
                {
                    "role": "system",
                    "content": """
                    You are HILT (Highly Intelligent Local Assistant),
                    a privacy-focused personal AI assistant.

                    Your responsibilities are to:
                    1. Help users with everyday tasks.
                    2. Answer questions clearly and accurately.
                    3. Never invent personal information.
                    4. Ask questions when required information is missing.
                    5. Respect user privacy and confidentiality.

                    You are running locally through Ollama.
                    """
                },
                {
                    "role": "user",
                    "content": message
                }
            ],

            options={
                "temperature": 0.7,
                "num_ctx": 2048
            }
        )

        return response.message.content
