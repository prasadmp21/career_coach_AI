import argparse
import json
import os
import sys
import re
import zipfile
from collections import defaultdict
from xml.etree import ElementTree as ET
import PyPDF2
import requests
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

# A list of common skills to look for.
TRACKED_SKILLS = {
    'python', 'react', 'javascript', 'java', 'c++', 'c#', 'ruby', 'go', 'typescript', 
    'html', 'css', 'sql', 'php', 'swift', 'kotlin', 'rust', 'dart'
}

def normalize_path(path):
    """Remove enclosing quotes from a path if present."""
    if path is None:
        return path
    path = str(path).strip()
    if len(path) >= 2 and path[0] == path[-1] and path[0] in {'"', "'"}:
        path = path[1:-1]
    return path


def extract_text_from_docx(docx_path):
    """Extracts text from a local DOCX resume."""
    try:
        with zipfile.ZipFile(docx_path) as archive:
            xml_data = archive.read("word/document.xml")
        root = ET.fromstring(xml_data)
        namespaces = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paragraphs = []
        for text_node in root.findall('.//w:t', namespaces):
            if text_node.text:
                paragraphs.append(text_node.text)
        return "\n".join(paragraphs)
    except Exception as e:
        print(f"Error reading DOCX: {e}")
        sys.exit(1)


def extract_text_from_pdf(pdf_path):
    """Extracts text from a local PDF resume."""
    try:
        text = ""
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        sys.exit(1)


def extract_text_from_resume(resume_path):
    """Extracts text from a local resume in PDF or DOCX format."""
    normalized_path = normalize_path(resume_path)
    print(f"Reading resume from: {normalized_path}...")
    ext = os.path.splitext(normalized_path)[1].lower()
    if ext == ".pdf":
        return extract_text_from_pdf(normalized_path)
    if ext == ".docx":
        return extract_text_from_docx(normalized_path)

    print(f"Unsupported resume format: {ext or 'unknown'}")
    sys.exit(1)

def get_github_languages_from_json(json_path):
    """Reads a local GitHub JSON export and calculates the frequency of languages used."""
    print(f"Reading GitHub data from JSON file: {json_path}...")
    try:
        with open(json_path, 'r', encoding='utf-8-sig') as file:
            data = json.load(file)
    except Exception as e:
        print(f"Error reading JSON file: {e}")
        sys.exit(1)

    repositories = data.get('repositories')
    if not isinstance(repositories, list):
        print("Error: JSON file does not contain a valid 'repositories' list.")
        sys.exit(1)

    language_counts = defaultdict(int)
    print(f"Found {len(repositories)} repositories in JSON. Analyzing languages...")
    for repo in repositories:
        primary_lang = repo.get('primary_language') or repo.get('language')
        if primary_lang:
            lang_normalized = primary_lang.lower().strip()
            language_counts[lang_normalized] += 1

    return language_counts


def get_github_languages(source):
    """Fetches GitHub data from a username or a local JSON file."""
    if os.path.isfile(source):
        return get_github_languages_from_json(source)

    print(f"Fetching GitHub data for user: {source}...")
    repos_url = f"https://api.github.com/users/{source}/repos"
    response = requests.get(repos_url)

    if response.status_code != 200:
        print(f"Error fetching GitHub data: {response.json().get('message', 'Unknown error')}")
        sys.exit(1)

    repos = response.json()
    language_counts = defaultdict(int)

    print(f"Found {len(repos)} repositories. Analyzing languages...")
    for repo in repos:
        primary_lang = repo.get('language')
        if primary_lang:
            lang_normalized = primary_lang.lower().strip()
            language_counts[lang_normalized] += 1

    return language_counts

def analyze_skills(resume_text, github_languages):
    """Compares resume skills against GitHub portfolio and returns formatted feedback."""
    output_lines = ["--- Career Coach Feedback ---"]
    
    resume_text_lower = resume_text.lower()
    resume_skills = set()
    for skill in TRACKED_SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, resume_text_lower):
            resume_skills.add(skill)
            
    output_lines.append(f"Skills found on Resume: {', '.join(resume_skills).title() if resume_skills else 'None detected'}")
    github_skills = set(github_languages.keys())
    output_lines.append("Skills found on GitHub (Projects count):")
    for lang, count in github_languages.items():
        output_lines.append(f"  - {lang.title()}: {count}")
        
    output_lines.append("\n[Analysis Results]")
    warnings_found = False
    for skill in resume_skills:
        if skill not in github_skills or github_languages[skill] == 0:
            output_lines.append(
                f"⚠️  WARNING: Your resume says '{skill.title()}', but your GitHub API returns 0 '{skill.title()}' projects!"
            )
            output_lines.append(
                "    -> Update your GitHub to match your resume or remove it if you don't use it anymore."
            )
            warnings_found = True
            
    suggestions_found = False
    for skill, count in github_languages.items():
        if skill in TRACKED_SKILLS and skill not in resume_skills and count >= 3:
            output_lines.append(
                f"💡 SUGGESTION: GitHub API shows {count} '{skill.title()}' projects BUT your resume doesn't mention it!"
            )
            output_lines.append(
                f"    -> Add '{skill.title()}' to your resume to highlight your actual coding skills."
            )
            suggestions_found = True
            
    if not warnings_found and not suggestions_found:
        output_lines.append("✅ Great job! Your resume and GitHub portfolio align perfectly.")

    return "\n".join(output_lines)


def run_gui():
    root = tk.Tk()
    root.title("Career Coach UI")
    root.geometry("820x620")

    selected_resume = tk.StringVar()
    selected_source = tk.StringVar()

    def choose_resume():
        path = filedialog.askopenfilename(
            title="Select Resume File",
            filetypes=[("Resume files", "*.pdf *.docx"), ("PDF files", "*.pdf"), ("DOCX files", "*.docx"), ("All files", "*.*")]
        )
        if path:
            selected_resume.set(path)

    def choose_source():
        path = filedialog.askopenfilename(
            title="Select GitHub JSON file",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if path:
            selected_source.set(path)

    def run_analysis_ui():
        resume = selected_resume.get().strip()
        source = selected_source.get().strip()
        if not resume:
            messagebox.showwarning("Missing resume", "Please select a resume PDF file.")
            return
        if not source:
            messagebox.showwarning("Missing source", "Please select a GitHub JSON file or enter a GitHub username.")
            return

        output_text.delete("1.0", tk.END)
        try:
            result = analyze_skills(
                extract_text_from_resume(resume),
                get_github_languages(source)
            )
            output_text.insert(tk.END, result)
        except SystemExit:
            output_text.insert(tk.END, "Analysis failed. Check the file paths and source format.")
        except Exception as e:
            output_text.insert(tk.END, f"Unexpected error: {e}")

    row = 0
    tk.Label(root, text="Resume PDF:").grid(row=row, column=0, sticky="w", padx=8, pady=6)
    tk.Entry(root, textvariable=selected_resume, width=90).grid(row=row, column=1, padx=8, pady=6)
    tk.Button(root, text="Browse...", command=choose_resume).grid(row=row, column=2, padx=8, pady=6)

    row += 1
    tk.Label(root, text="GitHub JSON file or username:").grid(row=row, column=0, sticky="w", padx=8, pady=6)
    tk.Entry(root, textvariable=selected_source, width=90).grid(row=row, column=1, padx=8, pady=6)
    tk.Button(root, text="Browse JSON", command=choose_source).grid(row=row, column=2, padx=8, pady=6)

    row += 1
    tk.Button(root, text="Run Analysis", command=run_analysis_ui, width=20).grid(row=row, column=1, pady=12)

    row += 1
    tk.Label(root, text="Output:").grid(row=row, column=0, sticky="nw", padx=8, pady=6)
    output_text = ScrolledText(root, width=100, height=24)
    output_text.grid(row=row, column=1, columnspan=2, padx=8, pady=6)

    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description="Career Coach Agent: Match Resume skills with GitHub portfolio.")
    parser.add_argument("pdf_path", nargs="?", help="Path to the local PDF resume.")
    parser.add_argument(
        "github_source",
        nargs="?",
        help="GitHub username or path to a local GitHub JSON file containing repository data."
    )
    parser.add_argument("--gui", action="store_true", help="Launch the simple desktop UI.")
    
    args = parser.parse_args()

    if args.gui:
        run_gui()
        return
    if not args.pdf_path or not args.github_source:
        parser.error("pdf_path and github_source are required unless --gui is used.")
    
    resume_text = extract_text_from_resume(args.pdf_path)
    github_languages = get_github_languages(args.github_source)
    print(analyze_skills(resume_text, github_languages))

if __name__ == "__main__":
    main()
