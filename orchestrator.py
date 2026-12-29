import pandas as pd
import time
from openai import RateLimitError
from pathlib import Path
from datetime import datetime
from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient

ENDPOINT = (
    "https://enterprise-ai-agent-lab-resource.services.ai.azure.com/"
    "api/projects/enterprise-ai-agent-lab"
)

AGENTS = {
    "knowledge": "enterprise-knowledge-assistant",
    "data": "enterprise-data-analyst",
    "research": "enterprise-research-agent",
    "reporting": "enterprise-reporting-agent",
}



def call_agent(project_client, agent_name, message):
    """Send a message to a Foundry agent with rate-limit retry handling."""

    client = project_client.get_openai_client(
        agent_name=agent_name
    )

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):
        try:
            print(f"\nCalling {agent_name} (attempt {attempt}/{max_attempts})...")

            conversation = client.conversations.create()

            response = client.responses.create(
                conversation=conversation.id,
                input=message,
            )

            result = response.output_text

            print(f"{agent_name} completed.")

            return result

        except RateLimitError:
            if attempt == max_attempts:
                print(f"{agent_name} failed after {max_attempts} attempts.")
                raise

            wait_seconds = attempt * 30

            print(
                f"Rate limit reached for {agent_name}. "
                f"Retrying in {wait_seconds} seconds..."
            )

            time.sleep(wait_seconds)

def save_agent_output(reports_folder, filename, content):
    """Save an individual agent's output to a Markdown file."""

    report_file = reports_folder / filename
    report_file.write_text(content, encoding="utf-8")

    print(f"Saved: {report_file}")



def main():
    user_request = input(
        "\nEnter your business question: "
    )

    # Load structured business data from CSV
    data_file = Path("data/sales_data.csv")

    if data_file.exists():
        sales_df = pd.read_csv(data_file)
        business_data = sales_df.to_string(index=False)
        print("\nSales data loaded successfully:")
        print(sales_df)
    else:
        business_data = None
        print("\nNo business data file found.")

     # Create reports folder if it does not exist.
    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    with (
        AzureCliCredential() as credential,
        AIProjectClient(
            endpoint=ENDPOINT,
            credential=credential,
            allow_preview=True,
        ) as project_client,
    ):

        # 1. Enterprise Knowledge Assistant
        knowledge_result = call_agent(
            project_client,
            AGENTS["knowledge"],
            f"""
            Find relevant internal company information for this request:

            {user_request}

            If no relevant internal information is available,
            clearly state that it is unavailable.
            """
        )
        save_agent_output(
            reports_folder,
            "knowledge_findings.md",
            knowledge_result,
        )

        
        # 2. Enterprise Data Analyst
        data_result = call_agent(
            project_client,
            AGENTS["data"],
            f"""
            Analyse the following business sales dataset.

            BUSINESS REQUEST:
            {user_request}

            SALES DATA:
            {business_data if business_data else "No structured data supplied."}

            Perform the following analysis where the data supports it:

            1. Calculate total revenue and total cost.
            2. Calculate total profit (revenue minus cost).
            3. Calculate overall profit margin.
            4. Calculate month-over-month revenue growth.
            5. Identify the highest and lowest revenue months.
            6. Calculate total orders.
            7. Identify important trends and business insights.
            8. Provide practical recommendations.

            Show the formulas and calculations.
            Use only the supplied dataset.
            Do not invent missing figures or assumptions.
            Clearly identify any data limitations.
            """
        )

        save_agent_output(
            reports_folder,
            "data_analysis.md",
            data_result,
        )

        # 3. Enterprise Research Agent
        research_result = call_agent(
            project_client,
            AGENTS["research"],
            f"""
            Research the external business context relevant to:

            {user_request}

            Provide findings and supporting references.
            """
        )
        save_agent_output(
            reports_folder,
            "research_findings.md",
            research_result,
        )

        # 4. Enterprise Reporting Agent
        reporting_input = f"""
        Prepare a professional executive report based on the
        following findings.

        BUSINESS REQUEST:
        {user_request}

        INTERNAL KNOWLEDGE FINDINGS:
        {knowledge_result}

        DATA ANALYSIS:
        {data_result}

        EXTERNAL RESEARCH:
        {research_result}

        Clearly distinguish internal information, data analysis,
        and external research. Do not invent missing information.
        Identify limitations and provide practical recommendations.

        IMPORTANT DATA SOURCE CLARIFICATION:

        The orchestrator loaded the structured sales dataset:
        {business_data if business_data else "No structured data was loaded."}

        The Data Analyst's calculations are based on this
        successfully loaded dataset.

        The Knowledge Assistant does not have access to
        this CSV because it is a separate structured data
        source. Do not interpret the Knowledge Assistant's
        inability to find the CSV as evidence that the
        dataset was unavailable.

        Only describe the CSV as available if the orchestrator
        successfully loaded it. If it was not loaded, clearly
        state that the structured dataset was unavailable.
        Clearly identify the figures as illustrative sample
        data, not verified company performance.
        """

        final_report = call_agent(
            project_client,
            AGENTS["reporting"],
            reporting_input,
        )

    print("\n" + "=" * 60)
    print("FINAL EXECUTIVE REPORT")
    print("=" * 60)
    print(final_report)

   

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = reports_folder / f"executive_report_{timestamp}.md"

    report_file.write_text(final_report, encoding="utf-8")

    print(f"\nReport saved successfully: {report_file}")



if __name__ == "__main__":
    main()
