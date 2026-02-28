def compare_papers(papers: list) -> dict:
    """
    papers: list of structured paper dictionaries
    """

    comparison = {
        "titles": [],
        "datasets": [],
        "methodologies": [],
        "metrics": [],
        "key_results": [],
        "contributions": []
    }

    for paper in papers:
        comparison["titles"].append(paper.get("title"))
        comparison["datasets"].append(paper.get("dataset"))
        comparison["methodologies"].append(paper.get("methodology"))
        comparison["metrics"].append(paper.get("evaluation_metrics"))
        comparison["key_results"].append(paper.get("key_results"))
        comparison["contributions"].append(paper.get("contribution"))

    return comparison