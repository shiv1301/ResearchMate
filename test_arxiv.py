import arxiv

client = arxiv.Client()

search = arxiv.Search(
    query="all:machine AND all:learning",
    max_results=5,
    sort_by=arxiv.SortCriterion.Relevance
)

try:
    results = list(client.results(search))

    print("Papers found:", len(results))

    for paper in results:
        print("\nTitle:", paper.title)
        print("URL:", paper.entry_id)

except Exception as e:
    print("Error:", repr(e))