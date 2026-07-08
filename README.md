# Career Coach

A simple Python tool that compares resume skills from a PDF file against GitHub language usage extracted from a GitHub username or a local GitHub JSON export.

## Features

- Extracts text from a resume PDF using `PyPDF2`
- Reads GitHub repository language data from either:
  - a local JSON file
  - GitHub API for a username
- Matches tracked skills between resume text and GitHub language usage
- Provides warnings when a skill appears on the resume but not in GitHub
- Provides suggestions when GitHub shows strong language usage that is missing from the resume
- Includes a simple Tkinter GUI mode

## Requirements

- Python 3.10+ (recommended)
- `PyPDF2`
- `requests`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

From the command line:

```bash
python career_coach.py <resume.pdf> <github_username_or_json_path>
```

Examples:

```bash
python career_coach.py resume.pdf octocat
python career_coach.py resume.pdf "GitHub REST API (Deep JSON Payload).json"
```

To launch the GUI:

```bash
python career_coach.py --gui
```

## Behavior

- If `github_source` is a file path, the script expects a JSON file with a top-level `repositories` list.
- If `github_source` is not a file path, the script queries the GitHub public API for repository language data.
- The script reports skills found in the resume and GitHub, then highlights mismatches.

## Notes

- The resume must be a PDF file.
- The GitHub JSON format should include repository objects containing `primary_language` or `language` fields.
- For best results, keep your resume skill keywords and GitHub projects aligned.
