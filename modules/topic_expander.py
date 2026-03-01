from config import client
def expand_topic(topic):
    prompt=f"""
    Act as a Subject Matter Expert and you have to do a Research Paper on the behalf of a Sudent
    Below is the topic of the Research Raper
    {topic}
    Step 1:
    Tell me whats needs to be done 

    Step 2:
    Generate a complete research paper outline suitable for this topic.
    Do NOT force traditional headings.
    The structure must depend on the topic type.

    Return strictly in JSON format:
    {{
        "what_needs_to_be_done": "...",
        "proposed_outline": [
            {{
                "section_title": "...",
                "subsections": ["...", "..."]
            }}
        ]
    }}
    """
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are an expert academic research planner."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content