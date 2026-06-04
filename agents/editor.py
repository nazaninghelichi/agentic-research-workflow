def editor_agent(task: str, client, model: str = "openai:gpt-4o") -> str:
    """Reflect on, critique, or revise a draft as an editorial agent."""
    print("=" * 36)
    print("Editor Agent")
    print("=" * 36)

    system_prompt = (
        "You are an editor agent specialized in reflecting on, critiquing, and revising "
        "academic drafts for clarity, accuracy, and coherence."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.7,
    )

    return response.choices[0].message.content
