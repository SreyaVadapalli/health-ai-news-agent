# health-ai-news-agent
# Healthcare AI News Agent

A Python agent that runs every morning, searches the web for the top healthcare-AI stories of the last 24 hours, and explains why each one matters to a hospital-software company.

Built with the Claude API (web search tool)

## How it works

```mermaid
flowchart LR
    A[GitHub Actions<br/>8:00 IST daily] --> B[main.py] --> C[agent.py]
    C <--> D[Claude]
    D <--> E[Web search]
    B --> F[digests/date.md]
```


**Focus:** clinical documentation AI, revenue cycle, hospital information systems, women's health AI, and regulation (FDA, CDSCO, ABDM).

## Run it

```bash
pip install -r requirements.txt
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
python main.py
```
