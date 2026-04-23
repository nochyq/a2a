import uuid


class EchoAgent:
    """Agent Engine wrapper for the Echo A2A Agent."""

    def set_up(self):
        print("EchoAgent.set_up() called")

    def query(self, message_text: str) -> dict:
        text = (message_text or "").strip()

        if text.startswith("!summarise"):
            result_text = "This is a mock one-sentence summary of the provided text."
        else:
            result_text = text

        return {
            "id": str(uuid.uuid4()),
            "status": {"state": "completed"},
            "artifacts": [
                {
                    "parts": [
                        {"type": "text", "text": result_text}
                    ]
                }
            ]
        }