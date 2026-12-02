"""Accio Issues - summon every issue carrying a given label from ONE repository."""
import os
import sys
import requests
from datetime import datetime

# Token is read from the environment - never hard-code it.
TOKEN = os.environ.get("GITHUB_TOKEN")
if not TOKEN:
    sys.exit("Set the GITHUB_TOKEN environment variable first.")

REPO = os.environ.get("GITHUB_REPO", "Cruciatus-code/Test-repo")  # owner/repo
LABEL = os.environ.get("GITHUB_LABEL", "good first issue")

ISSUES_URL = f"https://api.github.com/repos/{REPO}/issues"

headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}


def accio_issues():
    """Fetch issues with the specified label from a single GitHub repository."""
    response = requests.get(ISSUES_URL, headers=headers, params={"labels": LABEL})

    if response.status_code == 200:
        issues = response.json()
        if issues:
            print(f"Total issues with label '{LABEL}': {len(issues)}")
            for issue in issues:
                created_at = datetime.strptime(issue.get("created_at"), "%Y-%m-%dT%H:%M:%SZ")
                print(f"Issue #{issue.get('number')}: {issue.get('title')}")
                print(f"Created at: {created_at}")
                print(f"URL: {issue.get('html_url')}\n")
        else:
            print(f"No issues found with label '{LABEL}'.")
    else:
        print(f"Failed to fetch issues: {response.status_code}")


if __name__ == "__main__":
    accio_issues()
