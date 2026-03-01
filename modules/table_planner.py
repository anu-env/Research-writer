from config import client

def plan_tables(topic, full_paper):

    prompt = f"""
    You are Subject matter expert...

    Based on the following research paper content:

    {full_paper}

    Decide the two most academically appropriate tables.

    Return JSON list format:

    [
      {{
        "title": "...",
        "columns": ["col1", "col2", "col3"]
      }},
      {{
        "title": "...",
        "columns": ["col1", "col2", "col3"]
      }}
    ]

    At least 2 tables.
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You design academic research tables."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content