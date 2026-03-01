from config import client

def generate_dynamic_table(topic, full_paper, table_title, columns):

    columns_str = " | ".join(columns)

    prompt = f"""
    Based on the following research paper:

    {full_paper}

    Create an academic table titled:
    "{table_title}"

    Use columns:
    {columns_str}

    Return plain text table using pipe format.
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You generate structured academic tables."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content