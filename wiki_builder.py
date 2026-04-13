import os

def create_page(title, content):

    os.makedirs("wiki/paper_summaries", exist_ok=True)

    filename = title.replace(" ", "_") + ".md"

    path = f"wiki/paper_summaries/{filename}"

    with open(path,"w") as f:

        f.write(f"# {title}\n\n")

        f.write(content)

    return filename