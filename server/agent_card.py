AGENT_CARD = {
    "id": "echo-agent-v1",
    "name": "Echo Agent",
    "version": "1.0.0",
    "description": "A simple agent that echoes back any text it receives.",
    "url": "https://echo-a2a-agent-beif2um7ja-uc.a.run.app",
    "capabilities": {
        "streaming": False,
        "pushNotifications": False
    },
    "defaultInputModes": ["text/plain"],
    "defaultOutputModes": ["text/plain"],
    "skills": [
        {
            "id": "echo",
            "name": "Echo",
            "description": "Returns the user message verbatim.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        },
        {
            "id": "summarise",
            "name": "Summarise",
            "description": "Returns a short summary of the user message.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        }
    ],
    "contact": {
        "email": "cyncyn2004@gmail.com"
    }
}

def validate_card(card: dict) -> bool:
    required_fields = [
        "id",
        "name",
        "version",
        "description",
        "url",
        "capabilities",
        "defaultInputModes",
        "defaultOutputModes",
        "skills",
        "contact"
    ]

    return all(field in card for field in required_fields)