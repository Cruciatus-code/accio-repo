"""Accio Issues (Across Repos) - summon every issue with a label from ALL repositories
and export them (with open/closed state) to an Excel file."""
import os
import sys
import requests
import pandas as pd

__author__ = "Lavisha"
__version__ = "1.0"
__description__ = ("Fetch GitHub issues opened with a specific label across repos "
                   "with their state (open/closed)")

# Token is read from the environment - never hard-code it.
# Create one at GitHub > Settings > Developer settings > Personal access tokens.
TOKEN = os.environ.get("GITHUB_TOKEN")
if not TOKEN:
    sys.exit("Set the GITHUB_TOKEN environment variable first.")

LABEL = os.environ.get("GITHUB_LABEL", "good first issue")

# Use https://api.github.com for github.com, or your GitHub Enterprise API URL.
API_URL = os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")
SEARCH_URL = f"{API_URL}/search/issues"
OUTPUT_FILE = os.environ.get("OUTPUT_FILE", "github_issues.xlsx")

headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}


def accio_issues_across_repos():
    response = requests.get(SEARCH_URL, headers=headers, params={"q": f"label:{LABEL}"})

    if response.status_code != 200:
        print(f"Failed to fetch issues: {response.status_code} - {response.text}")
        return

    issues = response.json().get("items", [])
    if not issues:
        print("No issues found with the specified label.")
        return

    print(f"Total issues with label '{LABEL}': {len(issues)}")

    issue_data = []
    for issue in issues:
        opened_date = pd.to_datetime(issue["created_at"]).strftime("%Y-%m-%d")
        closed_at = issue["closed_at"]  # null if still open
        closed_date = pd.to_datetime(closed_at).strftime("%Y-%m-%d") if closed_at else "Open"

        issue_data.append({
            "Issue Number": issue["number"],
            "Title": issue["title"],
            "Repository": issue["repository_url"].replace(f"{API_URL}/repos/", ""),
            "URL": issue["html_url"],
            "Opened Date": opened_date,
            "Closed Date": closed_date,
        })

    pd.DataFrame(issue_data).to_excel(OUTPUT_FILE, index=False)
    print(f"Exported {len(issues)} issues to '{OUTPUT_FILE}'.")


if __name__ == "__main__":
    accio_issues_across_repos()
