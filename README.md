<div align="center">

# Accio Repo

### *"Accio, Issues!"* — summon your GitHub issues with a flick of the wand

![Python](https://img.shields.io/badge/python-3.8%2B-3776AB?logo=python&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub-REST%20API-181717?logo=github)
![pandas](https://img.shields.io/badge/pandas-Excel%20export-150458?logo=pandas&logoColor=white)
![Magic](https://img.shields.io/badge/magic-100%25-8A2BE2)

</div>

---

## What is this?

In the wizarding world, the **Summoning Charm** (*Accio*) brings a distant object flying straight to your hand.
This repo does the same for GitHub issues: point it at a **label**, and every matching issue — from one repo or from *every* repo you can see — comes flying back to you.

| Spell | Script | What it summons |
|---|---|---|
| **Accio Issues** | [`accio_issues.py`](accio_issues.py) | Issues with a label from a **single repository**, printed to the console |
| **Accio Issues (Across Repos)** | [`accio_issues_across_repos.py`](accio_issues_across_repos.py) | Issues with a label from **all repositories**, exported to an **Excel** sheet with open/closed state |

## Features

- Filter by any label (`good first issue`, `bug`, `help wanted`, …)
- Search across every repository using the GitHub Search API
- Excel export: issue number, title, repository, URL, opened date, closed date (or `Open`)
- Works with **github.com** and **GitHub Enterprise** (via `GITHUB_API_URL`)
- Token is read from an environment variable — never stored in code

## Setup

```bash
git clone https://github.com/Cruciatus-code/accio-repo.git
cd accio-repo

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a **Personal Access Token** at *GitHub → Settings → Developer settings → Personal access tokens* (the `repo` scope is needed for private repos), then export it:

```bash
export GITHUB_TOKEN="your_token_here"
```

> Treat your token like a Horcrux — never commit it, never paste it into code.

## Casting the spells

### 1. Single repository

```bash
export GITHUB_REPO="Cruciatus-code/Test-repo"
export GITHUB_LABEL="good first issue"
python accio_issues.py
```

Example output:

```
Total issues with label 'good first issue': 2
Issue #12: Fix typo in docs
Created at: 2024-09-01 10:22:31
URL: https://github.com/Cruciatus-code/Test-repo/issues/12
```

### 2. Across all repositories → Excel

```bash
export GITHUB_LABEL="good first issue"
export GITHUB_API_URL="https://api.github.com"   # or your GitHub Enterprise API URL
python accio_issues_across_repos.py
```

Produces `github_issues.xlsx`:

| Issue Number | Title | Repository | URL | Opened Date | Closed Date |
|---|---|---|---|---|---|
| 42 | Sample issue | org/repo | https://… | 2024-09-12 | Open |

## Configuration

| Variable | Required | Default | Description |
|---|---|---|---|
| `GITHUB_TOKEN` | Yes | — | Personal Access Token |
| `GITHUB_LABEL` | No | `good first issue` | Label to summon |
| `GITHUB_REPO` | No | `Cruciatus-code/Test-repo` | `owner/repo` (single-repo script) |
| `GITHUB_API_URL` | No | `https://api.github.com` | API base URL (cross-repo script) |
| `OUTPUT_FILE` | No | `github_issues.xlsx` | Excel output path (cross-repo script) |

## Repo layout

```
accio-repo/
├── accio_issues.py                # single-repo summoning
├── accio_issues_across_repos.py   # cross-repo summoning + Excel export
├── requirements.txt
├── .github/ISSUE_TEMPLATE/        # feedback / suggestion / question forms
└── README.md
```

## Feedback, suggestions and questions

Found a bug, have an idea, or need help? **[Open an issue](../../issues/new/choose)** and pick a template. Each one is labelled automatically so it's easy to triage:

| I want to... | Template | Label |
|---|---|---|
| Share feedback | Feedback | `feedback` |
| Suggest a feature or improvement | Suggestion | `suggestion` |
| Ask a question | Question | `question` |

You can also add or change labels yourself from the sidebar of any issue. Please never paste your GitHub token in an issue.

## Notes

- The GitHub Search API returns up to **30 results per page** by default; pagination is not implemented yet.
- Issues and pull requests are both returned by the search endpoint.

---

<div align="center">

*"I solemnly swear that I am up to no good… but my issues are all tracked."*

Made by **Lavisha**

</div>
