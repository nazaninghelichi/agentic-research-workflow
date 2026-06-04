def writer_agent(task: str, client, model: str = "openai:gpt-4o") -> str:
    """Draft, expand, or summarize text as an academic writing agent."""
    print("=" * 36)
    print("Writer Agent")
    print("=" * 36)

    system_prompt = (
        "You are a writing agent specialized in generating clear, well-structured "
        "academic research summaries and reports."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=1.0,
    )

    return response.choices[0].message.content
