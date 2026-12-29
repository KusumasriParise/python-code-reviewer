# 🐍 Python Code Reviewer

A beginner-friendly Python code review application built using Python and Streamlit. It analyzes Python code, detects syntax errors, identifies code-quality issues, explains common warnings, and generates basic code improvement suggestions.

## Features

- **Syntax Analysis:** Detects Python syntax errors.
- **Code Quality Analysis:** Uses Pylint to identify coding issues.
- **Warning Explanations:** Explains common Pylint warnings in simple English.
- **Automatic Code Improvement:** Adds basic module and function docstrings.
- **Downloadable Report:** Downloads a Python code review report.

## Technologies Used

- Python
- Streamlit
- Pylint
- Abstract Syntax Trees (AST)

## Project Structure

```text
python-code-reviewer/
│
├── app.py
├── explanations.py
├── improver.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd python-code-reviewer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows CMD:

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. Enter or paste Python code into the application.
2. Click **Review Code**.
3. View syntax and code-quality analysis.
4. Read explanations for detected warnings.
5. Click **Improve My Code** to generate basic improvement suggestions.
6. Download the review report.

## Limitations

- Automatic improvements are rule-based and currently focus on adding docstrings.
- Generated docstrings are placeholders and may need manual editing.
- Pylint scores measure code quality, not program correctness.
- The application does not currently use an AI model.

## Future Enhancements

- AI-powered code explanations.
- More advanced code improvements.
- Support for additional Pylint warnings.
- Improved downloadable reports.

## Author

**Parise Kusuma Sri**

