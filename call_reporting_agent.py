from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient

endpoint = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

agent_name = "enterprise-reporting-agent"

user_message = """
Prepare an executive report on the benefits and challenges of
generative AI adoption in enterprise businesses.

Include:
1. Executive summary
2. Key business benefits
3. Main challenges and risks
4. Business opportunities
5. Practical recommendations
6. Conclusion

Use clear, professional business language.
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

    print("\nReporting Agent response:")
    print(response.output_text)