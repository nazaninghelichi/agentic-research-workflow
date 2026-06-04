import ast


def planner_agent(topic: str, client, model: str = "openai:o4-mini") -> list[str]:
    """Generate a step-by-step research plan as a Python list of strings."""
    user_prompt = f"""You are a planning agent responsible for organizing a research workflow \
with multiple intelligent agents.

Available agents:
- A research agent who can search the web, Wikipedia, and arXiv.
- A writer agent who can draft research summaries.
- An editor agent who can reflect and revise the drafts.

Your job is to write a clear, step-by-step research plan **as a valid Python list**, \
where each step is a string. Each step should be atomic, executable, and must rely only \
on the capabilities of the above agents.

DO NOT include irrelevant tasks like "create CSV", "set up a repo", "install packages", etc.
DO include real research-related tasks (e.g., search, summarize, draft, revise).
DO assume tool use is available.
DO NOT include explanation text — return ONLY the Python list.
The final step should be to generate a Markdown document containing the complete research report.

Topic: "{topic}"
"""
    messages = [{"role": "user", "content": user_prompt}]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=1,
    )

    steps_str = response.choices[0].message.content.strip()
    return ast.literal_eval(steps_str)
