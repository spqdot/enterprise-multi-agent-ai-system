
from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential

PROJECT_ENDPOINT = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

AGENT_NAME = "enterprise-knowledge-assistant"


def main():
    print("Connecting to Microsoft Foundry...")

    credential = AzureCliCredential()

    project_client = AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=credential,
        allow_preview=True,
    )

    try:
        openai_client = project_client.get_openai_client(
            agent_name=AGENT_NAME
        )

        conversation = openai_client.conversations.create()

        response = openai_client.responses.create(
            conversation=conversation.id,
            input="Hello! Please introduce yourself and explain your role.",
        )

        print("\nKnowledge Assistant response:")
        print(response.output_text)

    finally:
        project_client.close()
        credential.close()


if __name__ == "__main__":
    main()
