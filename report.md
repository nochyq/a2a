# Section 3

### 1. Why does the request use a client-generated id rather than a server-generated one? What problem does this solve in distributed systems?
A client-generated ID lets the client keep track of its request before the server responds. This is useful in distributed systems because requests can fail or get delayed, so having your own ID helps with things like retries, avoiding duplicates, and making sure you’re matching the right response to the right request.

### 2. The status.state can be "working". Under what circumstances would a server return this state in a non-streaming call, and how should a client react?
The server might return "working" if the task takes longer to complete, like if it’s processing a large file or calling another service. In that case, the client shouldn’t assume the task is done yet. Instead, it should treat it as incomplete and either check again later or follow whatever async process the system uses.

### 3. What is the purpose of the sessionId field? Give a concrete example of two related tasks that should share a session.
The sessionId is used to group related tasks together so they can share context. For example, a user might first ask “Summarize this article” and then follow up with “Make it shorter.” Both of those requests should use the same sessionId because they are part of the same interaction.

### 4. The parts array supports types text, file, and data. Describe a realistic multi-agent workflow where all three part types appear in a single conversation.
One example could be a system where a user sends a text request asking for analysis, uploads a file like a report, and includes structured data such as preferences or filters. One agent could read the file, another could process the structured data, and a final agent could combine everything into a summary or recommendation.

# Section 4

### (a) What the --allow-unauthenticated flag does and its security implications
The --allow-unauthenticated flag makes the Cloud Run service public, meaning anyone with the URL can send requests without logging in. This is useful for testing and simple use cases, but it can be risky because it exposes the service to anyone, so it wouldn’t be ideal for sensitive or production systems.

### (b) How Cloud Run scales to zero and what cold start latency means for A2A clients
Cloud Run can scale all the way down to zero when there’s no traffic, which helps save cost. When a new request comes in after that, it has to start a new container, which causes a delay called a cold start. This means the first request after inactivity might take longer than usual.

# Section 5

### (a) Difference between Cloud Run vs Agent Engine
Cloud Run is a general platform where you deploy your app as a container and handle everything through HTTP. It’s flexible and works well for APIs like the A2A server. Agent Engine, on the other hand, is designed specifically for AI agents. It handles things like deployment and lifecycle automatically, so it’s more specialized and easier to use for agent-based systems.

### (b) Why query() is synchronous
The query() method is synchronous because Agent Engine expects a standard function it can call for each request. Even if the original logic could be async, the wrapper converts it into a normal function so the system can run it consistently.

# Section 6

## Request/Response Log Output
```
[REQUEST] GET https://echo-a2a-agent-beif2um7ja-uc.a.run.app/.well-known/agent.json
[RESPONSE] Status: 200
[RESPONSE] Body: {'id': 'echo-agent-v1', 'name': 'Echo Agent', 'version': '1.0.0', 'description': 'A simple agent that echoes back any text it receives.', 'url': 'https://echo-a2a-agent-beif2um7ja-uc.a.run.app', 'capabilities': {'streaming': False, 'pushNotifications': False}, 'defaultInputModes': ['text/plain'], 'defaultOutputModes': ['text/plain'], 'skills': [{'id': 'echo', 'name': 'Echo', 'description': 'Returns the user message verbatim.', 'inputModes': ['text/plain'], 'outputModes': ['text/plain']}, {'id': 'summarise', 'name': 'Summarise', 'description': 'Returns a short summary of the user message.', 'inputModes': ['text/plain'], 'outputModes': ['text/plain']}], 'contact': {'email': 'cyncyn2004@gmail.com'}}
Agent name: Echo Agent
Skills:
- Echo
- Summarise
[REQUEST] POST https://echo-a2a-agent-beif2um7ja-uc.a.run.app/tasks/send
[REQUEST] Payload: {'id': '3cb2b697-8863-468d-bfcd-2e06bc7505a2', 'sessionId': None, 'message': {'role': 'user', 'parts': [{'type': 'text', 'text': 'Hello from the client!'}]}}
[RESPONSE] Status: 200
[RESPONSE] Body: {'id': '3cb2b697-8863-468d-bfcd-2e06bc7505a2', 'status': {'state': 'completed', 'message': None}, 'artifacts': [{'index': 0, 'name': 'result', 'parts': [{'type': 'text', 'text': 'Hello from the client!'}]}]}
Response: Hello from the client!
```
## UML Sequence Diagram

```
User        A2AClient        A2AServer        handlers.py
 |              |                 |                 |
 | run demo.py  |                 |                 |
 |------------->|                 |                 |
 |              | GET /.well-known/agent.json       |
 |              |---------------->|                 |
 |              | Agent Card JSON |                 |
 |              |<----------------|                 |
 |              | POST /tasks/send                  |
 |              |---------------->|                 |
 |              |                 | handle_task()   |
 |              |                 |---------------> |
 |              |                 | result text     |
 |              |                 | <---------------|
 |              | response JSON   |                 |
 |              |<----------------|                 |
 | final output |                 |                 |
 |<-------------|                 |                 |
```

## Retry and Idempotency

If a client loses connection after sending a request, it can retry using the same task ID. This helps avoid duplicate processing because the server can recognize that it’s the same request. The id field is what makes this possible.