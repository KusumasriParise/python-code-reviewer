
import ast
import subprocess
import sys
import tempfile
import os
import re
import streamlit as st

from explanations import explain_warning
from improver import improve_code
if "review_report" not in st.session_state:
    st.session_state.review_report = ""

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Python Code Reviewer",
    page_icon="🐍",
    layout="wide"
)

st.title("🐍 Python Code Reviewer")

st.write(
    "Analyze Python code, identify errors, "
    "understand warnings, and improve your code."
)


# =====================================
# 2. CODE INPUT
# =====================================

code = st.text_area(
    "Paste your Python code:",
    height=300,
    placeholder="def add(a, b):\n    return a + b"
)

level = st.selectbox(
    "Select review level",
    ["Beginner", "Advanced"]
)


# =====================================
# 3. WARNING CODE MAPPING
# =====================================

warning_codes = {
    "C0304": "missing-final-newline",
    "C0114": "missing-module-docstring",
    "C0116": "missing-function-docstring",
    "W0612": "unused-variable",
    "C0103": "invalid-name"
}


# =====================================
# 4. REVIEW CODE BUTTON
# =====================================

if st.button("Review Code", type="primary"):

    if not code.strip():

        st.warning("Please enter Python code.")

    else:

        # ---------------------------------
        # Syntax Analysis
        # ---------------------------------

        st.subheader("1. Syntax Analysis")

        try:

            ast.parse(code)

            st.success("No syntax errors detected!")

            # ---------------------------------
            # Pylint Code Quality Analysis
            # ---------------------------------

            st.subheader("2. Code Quality Analysis")

            temp_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    mode="w",
                    suffix=".py",
                    encoding="utf-8",
                    delete=False,
                    newline="\n"
                ) as temp_file:

                    temp_file.write(code)
                    temp_path = temp_file.name

                result = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "pylint",
                        "--score=y",
                        temp_path
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30
                )

                output = result.stdout + result.stderr
                st.session_state.review_report = f"""
                PYTHON CODE REVIEW REPORT

                ========================
                1. ORIGINAL PYTHON CODE
                ========================

                {code}

                ========================
                2. SYNTAX ANALYSIS
                ========================

                No syntax errors detected.

                ========================
                3. CODE QUALITY ANALYSIS
                ========================

                {output}
                """
                if output.strip():

                    st.code(output, language="text")

                    # ---------------------------------
                    # Simple English Explanations
                    # ---------------------------------

                    st.subheader("3. Simple English Explanations")

                    found_warnings = []

                    for line in output.splitlines():

                        match = re.search(
                            r"\b([A-Z]\d{4})\b",
                            line
                        )

                        if match:

                            warning_code = match.group(1)

                            warning_name = warning_codes.get(
                                warning_code,
                                "unknown"
                            )

                            found_warnings.append(
                                (warning_code, warning_name, line)
                            )

                    if found_warnings:

                        for warning_code, warning_name, line in found_warnings:

                            if warning_name == "unknown":

                                explanation = {
                                    "meaning": "Pylint detected a code-quality issue.",
                                    "reason": "Your code may not follow a Python coding guideline.",
                                    "solution": "Read the original Pylint message and update your code."
                                }

                            else:

                                explanation = explain_warning(warning_name)

                            with st.expander(
                                f"{warning_code} - {warning_name}",
                                expanded=True
                            ):

                                st.write("**Original Pylint message:**")
                                st.code(line, language="text")

                                st.write("**Meaning:**")
                                st.write(explanation["meaning"])

                                st.write("**Why it happens:**")
                                st.write(explanation["reason"])

                                st.write("**How to fix:**")
                                st.info(explanation["solution"])

                    else:

                        st.success("No recognized warnings found.")

                else:

                    st.info("No Pylint messages returned.")

            except subprocess.TimeoutExpired:

                st.error("Code analysis took too long.")

            except Exception as error:

                st.error(f"Analysis failed: {error}")

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

        except SyntaxError as error:

            st.error(f"Syntax Error: {error}")

            st.warning(
                "Fix syntax errors before running code-quality analysis."
            )


# =====================================
# 5. AUTOMATIC CODE IMPROVEMENT
# =====================================

st.divider()

st.subheader("4. Automatic Code Improvement")

st.write(
    "Generate a basic improved version of your Python code."
)

if st.button("Improve My Code"):

    if not code.strip():

        st.warning("Please enter Python code first.")

    else:

        try:

            improved_code, error = improve_code(code)

            if error:

                st.error(error)

            else:

                st.success("Improved code suggestion generated!")

                st.write("**Your improved Python code:**")

                st.code(
                    improved_code,
                    language="python"
                )

                st.download_button(
                    label="Download Improved Code",
                    data=improved_code,
                    file_name="improved_code.py",
                    mime="text/x-python"
                )

        except Exception as error:

            st.error(f"Improvement failed: {error}")

        # Download Review Report

if st.session_state.review_report:

    st.subheader("5. Download Review Report")

    st.download_button(
        label="Download Review Report",
        data=st.session_state.review_report,
        file_name="python_code_review_report.txt",
        mime="text/plain"
    )
# =====================================
# 6. FOOTER
# =====================================

st.divider()

st.caption(
    "Python Code Reviewer | Built with Python and Streamlit"
)
