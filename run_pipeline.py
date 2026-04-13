import os
from paper_reader import read_pdf
from analyze_paper import analyze
from wiki_builder import create_page
from generate_slides import create_ppt

folder = "papers"

for file in os.listdir(folder):

    if file.endswith(".pdf"):

        path = os.path.join(folder,file)

        text = read_pdf(path)

        analysis = analyze(text)

        page = create_page(file.replace(".pdf",""),analysis)

        create_ppt(file.replace(".pdf",""),analysis)

        print("Processed:",file)