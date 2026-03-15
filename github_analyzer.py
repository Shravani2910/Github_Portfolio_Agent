import requests

def get_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)

    repos = response.json()

    repo_data = []

    for repo in repos:
        repo_data.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "language": repo["language"]
        })

    return repo_data