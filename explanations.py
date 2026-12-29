
def explain_warning(message):
    """Explain common Pylint warnings in simple English."""

    explanations = {
        "missing-final-newline": {
            "meaning": "Your Python file does not end with a new line.",
            "reason": "Python style guidelines recommend a newline at the end of every file.",
            "solution": "Press Enter at the end of your code."
        },
        "missing-module-docstring": {
            "meaning": "Your Python file does not have a description.",
            "reason": "A module docstring explains the purpose of the file.",
            "solution": 'Add """My Python program.""" at the top of your file.'
        },
        "missing-function-docstring": {
            "meaning": "Your function does not have a description.",
            "reason": "A docstring helps other developers understand your function.",
            "solution": 'Add """Describe what this function does.""" inside the function.'
        },
        "unused-variable": {
            "meaning": "You created a variable but never used it.",
            "reason": "Unused variables make code confusing.",
            "solution": "Remove the variable if it is not needed."
        },
        "invalid-name": {
            "meaning": "Your variable or function name does not follow Python naming conventions.",
            "reason": "Consistent naming makes code easier to read.",
            "solution": "Use lowercase_with_underscores for normal variables and functions."
        }
    }

    return explanations.get(
        message,
        {
            "meaning": "Pylint detected a code-quality issue.",
            "reason": "Your code may not follow a Python coding guideline.",
            "solution": "Read the Pylint message and update your code."
        }
    )
