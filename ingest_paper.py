import arxiv
import os

save_path = "papers"

os.makedirs(save_path, exist_ok=True)

query = "image captioning"

search = arxiv.Search(
    query=query,
    max_results=5,
    sort_by=arxiv.SortCriterion.SubmittedDate
)

for result in search.results():

    pdf = result.download_pdf(dirpath=save_path)

    print("Downloaded:", result.title)