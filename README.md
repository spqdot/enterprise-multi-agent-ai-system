# Enterprise Multi-Agent AI System

An enterprise-oriented multi-agent AI application built using **Microsoft Azure AI Foundry, Python, OpenAI and Streamlit**.

The project demonstrates how specialised AI agents can collaborate to retrieve knowledge, analyse structured business data, conduct external research and generate executive reports.

## Project Overview

This system uses four specialised AI agents coordinated through a Python orchestrator.

Each agent performs a dedicated task, and the orchestrator combines their outputs into a consolidated business report.

The project also includes an interactive Sales Analytics Dashboard that supports CSV uploads and visualises key business performance indicators.

## Multi-Agent Architecture

```mermaid
flowchart TD
    A[User Business Request] --> B[Python Orchestrator]

    B --> C[Enterprise Knowledge Assistant]
    B --> D[Enterprise Data Analyst]
    B --> E[Enterprise Research Agent]

    C --> F[Enterprise Reporting Agent]
    D --> F
    E --> F

    F --> G[Executive Business Report]

    H[Sales CSV Dataset] --> D
    H --> I[Streamlit Sales Dashboard]
    I --> J[Interactive Charts and KPIs]
```

## AI Agents

### 1. Enterprise Knowledge Assistant
- Retrieves relevant internal company information.
- Answers questions using available knowledge sources.
- Identifies missing information rather than inventing facts.

### 2. Enterprise Data Analyst
- Analyses structured business datasets.
- Calculates revenue, cost, profit and profit margins.
- Identifies trends and business performance indicators.
- Provides data-driven insights and recommendations.

### 3. Enterprise Research Agent
- Conducts external business research.
- Identifies relevant information and supporting references.
- Distinguishes external research from internal company information.

### 4. Enterprise Reporting Agent
- Consolidates the outputs from the other agents.
- Generates structured executive reports.
- Presents key findings, opportunities, risks and recommendations.
- Identifies data limitations and source inconsistencies.

## Sales Analytics Dashboard

An interactive dashboard developed using Streamlit, Pandas and Plotly.

Features:
- Upload custom sales CSV datasets.
- Display total revenue, cost, profit and profit margin.
- Compare monthly revenue and costs.
- Visualise monthly profit trends.
- Analyse profit margins and order volumes.
- Display detailed sales data.


## Project Screenshots

### Microsoft Azure AI Foundry – Four AI Agents

![Four AI Agents](screenshots/foundry-agents.png)

### Enterprise Sales Analytics Dashboard

![Sales Analytics Dashboard](screenshots/sales-dashboard.png)


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and orchestration |
| Microsoft Azure AI Foundry | Agent creation and management |
| Azure AI Projects SDK | Programmatic agent integration |
| OpenAI | LLM-powered agent interactions |
| Pandas | Structured data analysis |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| Git and GitHub | Version control |

## Project Structure

```text
enterprise-multi-agent-ai-system/
│
├── data/
│   └── sales_data.csv
│
├── reports/                 # Generated reports (local)
│
├── orchestrator.py
├── hello_agent.py
├── call_data_analyst.py
├── call_research_agent.py
├── call_reporting_agent.py
│
├── sales_dashboard.py
│
├── test_data_analyst.py
├── test_foundry_agent.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.12
- Microsoft Azure AI Foundry project
- Azure CLI
- Git

### 1. Clone the repository

```bash
git clone https://github.com/spqdot/enterprise-multi-agent-ai-system.git

cd enterprise-multi-agent-ai-system
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install azure-identity azure-ai-projects agent-framework-foundry agent-framework-openai openai pandas streamlit plotly
```

### 4. Configure Azure authentication

Log in using Azure CLI:

```bash
az login
```

Configure the Azure AI Foundry project endpoint in the application according to your own Azure project.

Do not commit API keys, credentials or private configuration files to GitHub.

### 5. Run the multi-agent application

```bash
python orchestrator.py
```

Enter a business question when prompted.

The orchestrator calls the four specialised agents and generates an executive report in the local `reports/` directory.

### 6. Run the Sales Analytics Dashboard

```bash
streamlit run sales_dashboard.py
```

Open the local Streamlit URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Example Business Analysis

The included sample dataset demonstrates monthly sales analysis.

The dashboard calculates:
- Total revenue
- Total cost
- Total profit
- Overall profit margin
- Monthly performance trends
- Order volumes

The included figures are illustrative sample data and do not represent verified company performance.

## Key Learning Outcomes

- Designing specialised AI agents in Microsoft Azure AI Foundry.
- Implementing multi-agent orchestration using Python.
- Connecting cloud-based AI agents programmatically.
- Integrating structured data analysis with LLM-based applications.
- Building interactive business intelligence dashboards.
- Combining multiple agent outputs into executive reports.
- Handling source attribution, missing information and data limitations.

## Future Enhancements

- Add automated agent evaluation and performance monitoring.
- Integrate enterprise document retrieval and RAG.
- Improve dashboard filtering and analytical capabilities.
- Add more advanced reporting and export functionality.
- Explore deployment and production-ready orchestration.

## Author

**Shrabani Panigrahi**

AI Engineering | Generative AI | Multi-Agent Systems | Python | Azure AI

GitHub: https://github.com/spqdot

---

*This is an evolving hands-on AI Engineering project exploring enterprise applications of multi-agent systems.*