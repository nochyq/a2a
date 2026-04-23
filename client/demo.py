from client.client import A2AClient

def main():
    with A2AClient("https://echo-a2a-agent-beif2um7ja-uc.a.run.app") as client:
        card = client.fetch_agent_card()
        print("Agent name:", card.get("name"))

        print("Skills:")
        for skill in client.get_skills():
            print("-", skill.get("name"))

        response = client.send_task("Hello from the client!")
        result = client.extract_text(response)

        print("Response:", result)


if __name__ == "__main__":
    main()