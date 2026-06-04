from datetime import datetime
from tools import research_tools


def research_agent(task: str, client, model: str = "openai:gpt-4o", return_messages: bool = False):
    """Execute a research task using arXiv, Tavily, and Wikipedia tools."""
    print("=" * 36)
    print("Research Agent")
    print("=" * 36)

    current_time = datetime.now().strftime("%Y-%m-%d")

    prompt = f"""You are a research assistant with access to the following tools:
- arxiv_tool: search academic papers on arXiv
- tavily_tool: perform general web searches
- wikipedia_tool: access encyclopedic knowledge

Current date: {current_time}

Task: {task}
"""
    messages = [{"role": "user", "content": prompt}]

    tools = [
        research_tools.arxiv_search_tool,
        research_tools.tavily_search_tool,
        research_tools.wikipedia_search_tool,
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        max_turns=6,
    )

    content = response.choices[0].message.content
    print(f"Output:\n{content}")

    return (content, messages) if return_messages else content
