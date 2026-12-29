
from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient

# Microsoft Foundry project endpoint
endpoint = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

agent_name = "enterprise-data-analyst"

user_message = (
    "Calculate the percentage growth from 100 to 125. "
    "Explain the calculation step by step."
)

with (
    AzureCliCredential() as credential,
    AIProjectClient(
        endpoint=endpoint,
        credential=credential,
        allow_preview=True,
    ) as project_client,
):
    # Connect directly to the existing Foundry agent
    openai_client = project_client.get_openai_client(
        agent_name=agent_name
    )

    print("Connected to:", openai_client.base_url)

    # Start a conversation
    conversation = openai_client.conversations.create()

    # Send the question to the agent
    response = openai_client.responses.create(
        conversation=conversation.id,
        input=user_message,
    )

    print("\nAgent response:")
    print(response.output_text)
