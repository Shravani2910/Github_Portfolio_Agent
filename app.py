import streamlit as st
import requests



st.set_page_config(page_title="AI GitHub Portfolio Evaluator", page_icon="🤖")

st.title("🤖 Agentic AI GitHub Portfolio Evaluator")

st.write("""
This AI system analyzes a developer's GitHub portfolio and generates insights about:
- Skills
- Portfolio Strength
- Weaknesses
- Career Recommendations
""")

def get_github_repos(username):

    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    repos = []

    for repo in data:

        repos.append({
            "name": repo["name"],
            "language": repo["language"],
            "stars": repo["stargazers_count"],
            "description": repo["description"]
        })

    return repos



def detect_skills(repos):

    skills = set()

    for repo in repos:
        if repo["language"]:
            skills.add(repo["language"])

    return list(skills)


def calculate_score(repos, skills):

    score = 0

    repo_count = len(repos)

    score += min(repo_count * 5, 40)

    score += min(len(skills) * 10, 30)

    stars = sum(repo["stars"] for repo in repos)

    score += min(stars, 30)

    return min(score, 100)


def analyze_strengths(repos, skills):

    strengths = []

    if len(repos) >= 5:
        strengths.append("✔ Good number of repositories")

    if len(skills) >= 3:
        strengths.append("✔ Diverse technology stack")

    stars = sum(repo["stars"] for repo in repos)

    if stars > 5:
        strengths.append("✔ Projects gaining community interest")

    return strengths



def analyze_weaknesses(repos, skills):

    weaknesses = []

    if len(repos) < 3:
        weaknesses.append("• Very few repositories")

    if len(skills) < 2:
        weaknesses.append("• Limited tech stack diversity")

    stars = sum(repo["stars"] for repo in repos)

    if stars == 0:
        weaknesses.append("• No repository stars yet")

    return weaknesses


def recommendations(repos, skills):

    rec = []

    if len(repos) < 5:
        rec.append("➡ Build more real-world projects")

    if len(skills) < 3:
        rec.append("➡ Explore additional programming languages")

    rec.append("➡ Improve README documentation")
    rec.append("➡ Deploy projects to cloud platforms")

    return rec


def ai_portfolio_insight(repos):

    languages = set()

    for repo in repos:
        if repo["language"]:
            languages.add(repo["language"])

    repo_count = len(repos)

    insight = ""

    insight += "Developer Portfolio Intelligence Report\n\n"

    if repo_count > 6:
        insight += "The developer actively builds projects and shows strong development consistency.\n\n"
    else:
        insight += "The developer should increase the number of practical projects.\n\n"

    if len(languages) >= 4:
        insight += "The portfolio demonstrates good technology diversity.\n\n"
    else:
        insight += "Expanding the technology stack would strengthen the portfolio.\n\n"

    insight += "Recommended Career Paths:\n"

    if "Python" in languages:
        insight += "- AI / Machine Learning Engineer\n"

    if "JavaScript" in languages:
        insight += "- Full Stack Developer\n"

    if "Java" in languages:
        insight += "- Backend Developer\n"

    if "C++" in languages:
        insight += "- Systems Engineer\n"

    insight += "\nImprovement Suggestions:\n"
    insight += "- Build deployed applications\n"
    insight += "- Contribute to open source\n"
    insight += "- Add detailed documentation to repositories\n"

    return insight


username = st.text_input("Enter GitHub Username")

if st.button("Analyze Portfolio"):

    repos = get_github_repos(username)

    if repos is None:
        st.error("GitHub user not found")
    else:

        skills = detect_skills(repos)
        score = calculate_score(repos, skills)

        strengths = analyze_strengths(repos, skills)
        weaknesses = analyze_weaknesses(repos, skills)
        recs = recommendations(repos, skills)

        ai_report = ai_portfolio_insight(repos)

        st.success("Portfolio Analysis Complete")



        st.subheader("📊 Portfolio Score")

        st.metric("Score", f"{score} / 100")
        st.progress(score / 100)

    
        st.subheader("🧠 Detected Skills")
        st.write(skills)

    
        st.subheader("💪 Strengths")

        for s in strengths:
            st.write(s)

    

        st.subheader("⚠ Weaknesses")

        for w in weaknesses:
            st.write(w)


        st.subheader("📈 Recommendations")

        for r in recs:
            st.write(r)


        st.subheader("🤖 AI Portfolio Intelligence Agent")

        st.write(ai_report)

    
        st.subheader("📁 Repositories Analyzed")

        for repo in repos:

            st.write(f"**{repo['name']}**")
            st.write(f"Language: {repo['language']}")
            st.write(f"Stars: {repo['stars']}")
            st.write("---")