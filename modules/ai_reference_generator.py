from config import client

def generate_references(topic, count=20):

    prompt = f"""
    Generate {count} academic references for a research paper titled:

    "{topic}"

    Requirements:
    - References must look realistic and scholarly
    - Use Harvard style format
    - Include author names, year, title, journal, volume, pages
    - Include DOI in standard format (10.xxxx/xxxxx)
    - Prefer publications between 2015–2024
    - Focus on only open-access or publicly available research
    - Do NOT repeat references

    Return as a numbered list only.
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are an academic citation generator."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content