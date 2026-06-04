# Agentic Research Workflow

A multi-agent system that generates a short research report on any topic through planning, tool-augmented research, writing, and editorial reflection.

Built as part of the DeepLearning.AI **Agentic AI** course (C1M5 graded lab, 40/40).

---

## Agent Architecture

```mermaid
flowchart TD
    A([User: Research Topic]) --> B["🧠 Planner Agent\n(openai:o4-mini)"]
    B -->|"returns list[str] of steps"| C["🎯 Executor Agent\n(openai:gpt-4o)"]

    C -->|"step routing loop"| D{"Which agent?"}

    D -->|"search task"| E["🔍 Research Agent\n(openai:gpt-4o)"]
    D -->|"drafting task"| F["✍️ Writer Agent\n(openai:gpt-4o)"]
    D -->|"revision task"| G["🧠 Editor Agent\n(openai:gpt-4o)"]

    E -->|"tool calls"| T1[arXiv]
    E -->|"tool calls"| T2[Tavily]
    E -->|"tool calls"| T3[Wikipedia]

    E --> H[(Shared History)]
    F --> H
    G --> H

    H -->|"enriched context for next step"| C
    H -->|"final step output"| I([Markdown Research Report])
```

---

## Agents

| Agent | Role | Model |
|---|---|---|
| **Planner** | Breaks the topic into an ordered list of atomic research steps | openai:o4-mini |
| **Executor** | Routes each step to the right agent; maintains shared history | openai:gpt-4o |
| **Research** | Runs tool-augmented searches across arXiv, Tavily, and Wikipedia | openai:gpt-4o |
| **Writer** | Drafts and expands research content into structured prose | openai:gpt-4o |
| **Editor** | Reflects on and revises drafts for clarity and accuracy | openai:gpt-4o |

---

## Project Structure

```
agentic-research-workflow/
├── agents/
│   ├── planner.py      # planner_agent: topic -> list of steps
│   ├── researcher.py   # research_agent: tool-augmented search
│   ├── writer.py       # writer_agent: drafting and summarization
│   ├── editor.py       # editor_agent: critique and revision
│   └── executor.py     # executor_agent: orchestration loop
├── tools/
│   └── research_tools.py   # arxiv_search_tool, tavily_search_tool, wikipedia_search_tool
├── main.py
├── requirements.txt
└── .env.example
```

---

## Setup

```bash
git clone https://github.com/nazaninghelichi/agentic-research-workflow.git
cd agentic-research-workflow
pip install -r requirements.txt
cp .env.example .env   # add your API keys
```

`.env` keys needed:

```
OPENAI_API_KEY=...
TAVILY_API_KEY=...
```

---

## Run

```bash
python main.py
```

Edit `topic` in `main.py` to research any subject. The executor runs up to 4 steps by default (`limit_steps=True`); set it to `False` for the full plan.

---

## Example Output

Topic: *"The ensemble Kalman filter for time series forecasting"*

The system plans a workflow, dispatches search and writing tasks across agents, and produces a Markdown research report synthesizing arXiv papers, web sources, and Wikipedia context.
