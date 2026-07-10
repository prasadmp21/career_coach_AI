# Career Coach AI

Career Coach AI is a Python application that compares the technical skills listed in a resume with the programming languages used in a user's GitHub repositories. It helps users identify inconsistencies between their resume and GitHub profile, making it easier to present an accurate and well-aligned technical portfolio.

---

# Overview

This project analyzes a resume in PDF format and compares the extracted skills with programming languages obtained from either the GitHub API or a local GitHub JSON export. Based on the comparison, it identifies matching skills, missing skills, and provides suggestions to improve the resume.

---

# Features

* Extracts text from PDF resumes using **PyPDF2**
* Retrieves repository language data from the GitHub API
* Supports local GitHub JSON exports
* Compares resume skills with GitHub programming languages
* Identifies skills present in the resume but not reflected in GitHub
* Suggests technologies to include in the resume based on GitHub activity
* Supports both Command Line Interface (CLI) and Tkinter GUI

---

# Tech Stack

* Python 3.10+
* PyPDF2
* Requests
* Tkinter
* GitHub REST API

---

# Project Structure

```text
career_coach_AI/
│── career_coach.py          # Main application
│── requirements.txt         # Project dependencies
│── README.md                # Project documentation
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/prasadmp21/career_coach_AI.git
```

Navigate to the project directory:

```bash
cd career_coach_AI
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# Usage

### Command Line

```bash
python career_coach.py <resume.pdf> <github_username_or_json_path>
```

### Examples

Using a GitHub username:

```bash
python career_coach.py resume.pdf octocat
```

Using a local GitHub JSON file:

```bash
python career_coach.py resume.pdf github_data.json
```

### GUI Mode

Launch the graphical interface:

```bash
python career_coach.py --gui
```

---

# How It Works

1. Reads the uploaded resume in PDF format.
2. Extracts text from the resume.
3. Retrieves GitHub repository language information using either:

   * A GitHub username through the GitHub REST API.
   * A local GitHub JSON export.
4. Compares the extracted resume skills with GitHub language usage.
5. Displays:

   * Matching skills
   * Missing skills
   * Suggestions
   * Warnings for skill mismatches

---

# Example Output

```text
Resume Skills:
- Python
- Java
- SQL

GitHub Languages:
- Python
- JavaScript

Suggestions:
- Consider adding JavaScript to your resume.

Warnings:
- SQL is listed in the resume but is not reflected in your GitHub repositories.
```

---

# Requirements

* Python 3.10 or later
* PyPDF2
* Requests

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Future Enhancements

* AI-powered resume recommendations
* ATS resume scoring
* Skill gap analysis
* Resume keyword optimization
* Export analysis reports as PDF
* LinkedIn profile integration
* Interactive dashboard

---

# Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

# License

This project is licensed under the MIT License.

---


GitHub: https://github.com/prasadmp21
