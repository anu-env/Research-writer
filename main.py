import json
from modules.topic_expander import expand_topic
from modules.ai_reference_generator import generate_references
from modules.section_writer import write_section
from modules.abstract_generator import generate_abstract
from modules.docx_exporter import export_to_docx

def main():
    print("==== AI Research Paper Writer =====\n")

    topic = input("Enter Research Topic -> ")

    # --- Generate Structure ---
    print("\nGenerating Paper Structure...\n")
    structure_raw = expand_topic(topic)

    cleaned = structure_raw.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
    if cleaned.startswith("json"):
        cleaned = cleaned[4:].strip()

    structure = json.loads(cleaned)
    print(structure)
    # --- Generate References ---
    print("\nGenerating AI-based references...\n")
    references = generate_references(topic)
    print(references)

    full_paper = ""

    # --- Dynamic Section Writing ---
    for section in structure["proposed_outline"]:
        section_title = section["section_title"]
        # --- Flatten subsections safely ---
        def flatten_subsections(subs):
            flat = []
            for item in subs:
                if isinstance(item, list):
                    flat.extend(item)
                else:
                    flat.append(item)
            return flat

        subsections_list = flatten_subsections(section["subsections"])
        subsections = ", ".join(subsections_list)

        print(f"\nWriting Section: {section_title}\n")

        section_text = write_section(
            topic,
            section_title,
            subsections,
            references
        )

        full_paper += f"\n\n# {section_title}\n\n{section_text}"

    # --- Generate Abstract ---
    print("\nGenerating Abstract & Keywords...\n")

    abstract_text = generate_abstract(topic, full_paper)

    print("\n--- ABSTRACT GENERATED ---\n")
    print(abstract_text)

    # --- Final Output ---
    final_output = f"""
TITLE:
{topic}

{abstract_text}

FULL PAPER:

{full_paper}

REFERENCES:
{references}
"""
    export_to_docx(topic, abstract_text, full_paper, references)
    print("✅ Word document generated: outputs/research_paper.docx")

    with open("outputs/full_paper.txt", "w", encoding="utf-8") as f:
        f.write(final_output)

    print("\n✅ Full paper (with abstract) saved to outputs/full_paper.txt")


if __name__ == "__main__":
    main()