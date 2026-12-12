"""Convert exam marks (0-100) to letter grades.

Rules (from the exam cell circular):
    75 and above -> A
    60 to 74     -> B
    50 to 59     -> C
    40 to 49     -> D
    below 40     -> F
"""


def grade(marks):
    if marks < 0 or marks > 100:
        raise ValueError("marks must be between 0 and 100")
    if marks >= 75:
        return "A"
    if marks >= 60:
        return "B"
    if marks >= 50:
        return "C"
    if marks >= 40:
        return "D"
    return "F"


def class_report(marks_by_student):
    """Return {student: grade} for a dict of {student: marks}."""
    return {name: grade(m) for name, m in marks_by_student.items()}
