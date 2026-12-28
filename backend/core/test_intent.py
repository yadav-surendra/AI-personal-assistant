from backend.core.intent_detector import IntentDetector

detector = IntentDetector()

messages = [
    "Hello HILT",
    "Remember that I prefer Python",
    "Find information in my uploaded PDF",
    "Draft an email to my professor",
    "Create a project report",
    "Search the latest AI research",
    "What do you remember about me?",
    "Explain Python programming",
    "Forget my previous programming preference"
]

for message in messages:
    intent = detector.detect_intent(message)

    print(f"Message: {message}")
    print(f"Intent:  {intent}")
    print("-" * 40)
