import os
import uuid
import vertexai
from vertexai.preview import reasoning_engines

# from agent_engine_wrapper import EchoAgent

PROJECT_ID = "a2a-lab-493322"
REGION = "us-central1"
STAGING_BUCKET = f"gs://{PROJECT_ID}-a2a-staging"

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

vertexai.init(
    project=PROJECT_ID,
    location=REGION,
    staging_bucket=STAGING_BUCKET,
)

class EchoAgent:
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

remote_agent = reasoning_engines.ReasoningEngine.create(
    EchoAgent(),
    requirements=[
        "google-cloud-aiplatform[agent_engines]==1.147.0",
        "cloudpickle==3.1.2",
    ],
    extra_packages=[
        os.path.join(CURRENT_DIR, "agent_engine_wrapper.py"),
    ],
    display_name="Echo A2A Agent",
    description="A2A Lab — Echo Agent on Agent Engine",
    gcs_dir_name="echo-a2a-agent",
)

print("Deployed! Resource name:", remote_agent.resource_name)
print("Engine ID:", remote_agent.resource_name.split("/")[-1])