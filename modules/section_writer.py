from config import client

def write_section(topic, section_title, subsections, references):

    prompt = f"""
    You are subject matter expert and writing a research paper.

    Title: {topic}

    Section: {section_title}

    Subsections:
    {subsections}

    Formatting rules:
    - Write section title implicitly (do NOT repeat it as ###)
    - For each subsection, use this exact format:
    ## Subsection Title

    - Do NOT use ### or ####
    - Do NOT use H4 headings
    - Use only subsection format with ##
    - Body text must follow under each subsection

    {references}

    Instructions:
    - Write academically
    - Include in-text citations 
    - Do NOT invent new references
    - Maintain logical flow
    - 600–900 words

    Begin writing the section.
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are an academic research writer."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content