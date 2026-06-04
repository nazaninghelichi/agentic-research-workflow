import re
import json

from agents.planner import planner_agent
from agents.researcher import research_agent
from agents.writer import writer_agent
from agents.editor import editor_agent


def _clean_json_block(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\n?", "", raw)
        raw = re.sub(r"\n?```$", "", raw)
    return raw.strip()


def executor_agent(topic: str, client, model: str = "openai:gpt-4o", limit_steps: bool = True) -> list:
    """Orchestrate the full research workflow by dispatching each plan step to the right agent."""
    agent_registry = {
        "research_agent": lambda task: research_agent(task, client, model),
        "writer_agent": lambda task: writer_agent(task, client, model),
        "editor_agent": lambda task: editor_agent(task, client, model),
    }

    plan_steps = planner_agent(topic, client)
    if limit_steps:
        plan_steps = plan_steps[:min(len(plan_steps), 4)]

    history = []

    for step in plan_steps:
        agent_decision_prompt = f"""You are an execution manager for a multi-agent research team.

Given the following instruction, identify which agent should perform it.
Return only a valid JSON object with two keys:
- "agent": one of ["research_agent", "editor_agent", "writer_agent"]
- "task": a string with the instruction the agent should perform

Only respond with a valid JSON object. Do not include explanations.

Instruction: "{step}"
"""
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": agent_decision_prompt}],
            temperature=0,
        )

        raw_content = response.choices[0].message.content
        agent_info = json.loads(_clean_json_block(raw_content))
        agent_name = agent_info["agent"]
        task = agent_info["task"]

        context = "\n".join(
            f"Step {j + 1} executed by {a}:\n{r}"
            for j, (s, a, r) in enumerate(history)
        )

        enriched_task = f"""You are {agent_name}.

Here is the context of what has been done so far:
{context}

Your next task is:
{task}
"""

        print(f"\nExecuting with agent: `{agent_name}` on task: {task}")

        if agent_name in agent_registry:
            output = agent_registry[agent_name](enriched_task)
            history.append((step, agent_name, output))
        else:
            output = f"Unknown agent: {agent_name}"
            history.append((step, agent_name, output))

        print(f"Output:\n{output}")

    return history
