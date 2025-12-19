import requests
import sys

def analyze_repo(repo_url):
    parts = repo_url.rstrip("/").split("/")
    owner, repo = parts[-2], parts[-1]

    base = f"https://api.github.com/repos/{owner}/{repo}"

    repo_data = requests.get(base).json()
    commits_data = requests.get(base + "/commits").json()

    print(f"\nRepository: {repo_data.get('full_name')}")
    print(f"Description: {repo_data.get('description')}")
    print(f"Stars: {repo_data.get('stargazers_count')}")
    print(f"Forks: {repo_data.get('forks_count')}")
    print(f"Primary Language: {repo_data.get('language')}")
    print(f"Recent Commits Fetched: {len(commits_data)}\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyzer.py <github_repo_url>")
    else:
        analyze_repo(sys.argv[1])
