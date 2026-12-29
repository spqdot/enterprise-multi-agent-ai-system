
from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential

PROJECT_ENDPOINT = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

AGENT_NAME = "enterprise-data-analyst"


def main():
    print("Connecting to Enterprise Data Analyst...")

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
            input=(
                "You are the Enterprise Data Analyst. "
                "Please introduce yourself and explain your main responsibilities."
            ),
        )

        print("\nData Analyst response:")
        print(response.output_text)

    finally:
        project_client.close()
        credential.close()


if __name__ == "__main__":
    main()
