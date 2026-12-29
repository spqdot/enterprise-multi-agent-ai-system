
from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient

endpoint = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

agent_name = "enterprise-research-agent"

user_message = """
Research the key benefits and risks of generative AI
in enterprise businesses.

Identify five important findings and provide reliable
external sources for each finding.
"""

with (
    AzureCliCredential() as credential,
    AIProjectClient(
        endpoint=endpoint,
        credential=credential,
        allow_preview=True,
    ) as project_client,
):
    openai_client = project_client.get_openai_client(
        agent_name=agent_name
    )

    print("Connected to:", openai_client.base_url)

    conversation = openai_client.conversations.create()

    response = openai_client.responses.create(
        conversation=conversation.id,
        input=user_message,
    )

    print("\nResearch Agent response:")
    print(response.output_text)
