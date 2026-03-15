def calculate_score(repos):

    repo_count = len(repos)

    languages = set(repo["language"] for repo in repos if repo["language"])

    stars = sum(repo["stars"] for repo in repos)

    score = 0

    score += min(repo_count * 5, 30)
    score += min(len(languages) * 10, 30)
    score += min(stars, 40)

    return min(score, 100)