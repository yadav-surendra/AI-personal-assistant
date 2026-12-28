import re
from typing import Literal

Intent = Literal[
    "general_chat",
    "memory",
    "document_search",
    "email",
    "document_creation",
    "web_search"
]


class IntentDetector:
    def detect_rule_based_intent(self, message: str):

        text = message.lower().strip()

        memory_patterns = [
            r"\bremember that\b",
            r"\bremember this\b",
            r"\bforget\b",
            r"\bwhat do you remember\b",
            r"\bmy preference\b",
            r"\bmy preferences\b",
            r"\bsave my\b",
            r"\bupdate my memory\b"
        ]

        for pattern in memory_patterns:
            if re.search(pattern, text):
                return "memory"

        return None

    def detect_intent(self, message: str) -> Intent:
        rule_intent = self.detect_rule_based_intent(message)

        if rule_intent:
            return rule_intent

        prompt = f"""
            You are an intent classification system for HILT.

            Classify the user's message into exactly ONE category.

            Categories:

        1. memory
            - Remember something about the user.
            - Save, update, or forget personal information.
            - Retrieve previously stored user preferences or facts.

        2. document_search
            - Search or retrieve information from uploaded documents.

        3. email
            - Draft, read, search, send, or manage emails.

        4. document_creation
            - Create reports, PDFs, DOCX files, or other documents.

        5. web_search
            - Search the internet for current or external information.

        6. general_chat
            - General questions, greetings, explanations, and conversations.

        IMPORTANT:
        - "Remember that I prefer Python" MUST be memory.
        - "What do you remember about me?" MUST be memory.
        - "Explain Python programming" MUST be general_chat.

        User message:
            {message}

        Return ONLY one category name.
        """

        from backend.llm.model_provider import LocalLLM

        llm = LocalLLM()

        response = llm.client.chat(
            model=llm.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0,
                "num_ctx": 1024
            }
        )

        intent = response.message.content.strip().lower()

        allowed_intents = [
            "general_chat",
            "memory",
            "document_search",
            "email",
            "document_creation",
            "web_search"
        ]

        if intent not in allowed_intents:
            return "general_chat"

        return intent
