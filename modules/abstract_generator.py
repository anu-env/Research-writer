from config import client

def generate_abstract(topic, full_paper):

    prompt = f"""
    You are an academic writer.

    Based on the following research paper content, write:

    1. A strong academic abstract (200–300 words)
    2. 5–7 research keywords

    Paper title:
    {topic}

    Paper content:
    {full_paper}

    Output format:

    ABSTRACT:
    ...

    KEYWORDS:
    ...
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You write high-quality academic abstracts."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content