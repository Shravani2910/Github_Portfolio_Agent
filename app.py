import streamlit as st
import requests


st.set_page_config(
    page_title="GitHub Portfolio AI Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 GitHub Portfolio Evaluation AI Agent")
st.write("Analyze a developer's GitHub portfolio and generate skill insights.")


def fetch_repositories(username):

    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    repos = response.json()

    repo_data = []

    for repo in repos:
        repo_data.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "language": repo["language"],
            "forks": repo["forks_count"]
        })

    return repo_data


def calculate_portfolio_score(repos):

    repo_count = len(repos)

    languages = set(
        repo["language"] for repo in repos if repo["language"] is not None
    )

    stars = sum(repo["stars"] for repo in repos)

    score = 0

    # Repository count score
    score += min(repo_count * 5, 30)

    # Language diversity
    score += min(len(languages) * 10, 30)

    # Popularity score
    score += min(stars, 40)

    return min(score, 100)

def analyze_portfolio(repos):

    repo_count = len(repos)

    languages = list(
        set(repo["language"] for repo in repos if repo["language"] is not None)
    )

    strengths = []
    weaknesses = []
    recommendations = []

    if repo_count >= 5:
        strengths.append("Good number of repositories")
    else:
        weaknesses.append("Limited number of projects")
        recommendations.append("Create more public projects")

    if len(languages) >= 3:
        strengths.append("Uses multiple programming languages")
    else:
        weaknesses.append("Limited tech stack diversity")
        recommendations.append("Explore more programming technologies")

    if repo_count >= 10:
        strengths.append("Active GitHub contributor")

    return {
        "languages": languages,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations
    }


username = st.text_input("Enter GitHub Username")


if st.button("Analyze Portfolio"):

    if username.strip() == "":
        st.warning("Please enter a GitHub username.")
    else:

        with st.spinner("Analyzing GitHub portfolio..."):

            repos = fetch_repositories(username)

        if repos is None:
            st.error("GitHub user not found or API error.")
        elif len(repos) == 0:
            st.info("No repositories found for this user.")
        else:

            score = calculate_portfolio_score(repos)

            analysis = analyze_portfolio(repos)

          
            st.success("Portfolio Analysis Complete")

            st.subheader("📊 Portfolio Score")
            st.metric(label="Score", value=f"{score} / 100")

            st.subheader("🧠 Detected Skills")
            st.write(analysis["languages"])

            st.subheader("💪 Strengths")
            if analysis["strengths"]:
                for s in analysis["strengths"]:
                    st.write(f"✔ {s}")
            else:
                st.write("No major strengths detected")

            st.subheader("⚠ Weaknesses")
            if analysis["weaknesses"]:
                for w in analysis["weaknesses"]:
                    st.write(f"• {w}")
            else:
                st.write("No major weaknesses detected")

            st.subheader("📈 Recommendations")
            if analysis["recommendations"]:
                for r in analysis["recommendations"]:
                    st.write(f"➡ {r}")
            else:
                st.write("Portfolio looks strong!")

        
            st.subheader("📁 Repositories Analyzed")

            repo_table = []

            for repo in repos:
                repo_table.append({
                    "Repository": repo["name"],
                    "Language": repo["language"],
                    "Stars": repo["stars"],
                    "Forks": repo["forks"]
                })

            st.dataframe(repo_table)