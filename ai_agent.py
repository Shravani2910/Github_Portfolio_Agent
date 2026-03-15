def analyze_portfolio(repos):

    repo_count = len(repos)

    languages = list(set(repo["language"] for repo in repos if repo["language"]))

    strengths = []
    weaknesses = []

    if repo_count >= 5:
        strengths.append("Good number of repositories")
    else:
        weaknesses.append("Limited number of projects")

    if len(languages) >= 3:
        strengths.append("Uses multiple programming languages")
    else:
        weaknesses.append("Limited tech stack diversity")

    return {
        "skills": languages,
        "strengths": strengths,
        "weaknesses": weaknesses
    }