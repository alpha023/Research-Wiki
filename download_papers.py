import arxiv
import os
import ssl
import certifi

# Correct SSL fix
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

client = arxiv.Client()

search = arxiv.Search(
    query="multimodal fine-tuning",
    max_results=10,
    sort_by=arxiv.SortCriterion.SubmittedDate
)

os.makedirs("papers", exist_ok=True)

for result in client.results(search):

    print("Downloading:", result.title)

    result.download_pdf(dirpath="papers")

    print("Saved:", result.title)