# Echo A2A Agent Project

## Setup Instructions

### 1. Clone the repository
git clone <your-repo-url>
cd a2a

### 2. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

### 3. Install dependencies
pip install -r server/requirements.txt
pip install httpx
pip install "google-cloud-aiplatform[agent_engines]"

### 4. Authenticate with Google Cloud
gcloud auth login
gcloud auth application-default login
gcloud config set project a2a-lab-493322

---

## Running Locally

### Start the server
From project root:
uvicorn server.main:app --reload --port 8000

### Run the client
python -m client.demo

---

## Cloud Run Deployment

### Deploy
bash cloud/deploy_cloud_run.sh

### Cloud Run Service URL
https://echo-a2a-agent-beif2um7ja-uc.a.run.app

### Test Cloud Run
curl https://echo-a2a-agent-beif2um7ja-uc.a.run.app/.well-known/agent.json

---

## Agent Engine Deployment

### Deploy
cd server
python deploy_agent_engine.py

### Test Agent Engine
from vertexai.preview import reasoning_engines

agent = reasoning_engines.ReasoningEngine(
    "projects/276529553171/locations/us-central1/reasoningEngines/4533216622332084224"
)

response = agent.query(message_text="Hello from Agent Engine!")
print(response)