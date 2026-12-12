"""Reference solution for Lab 6. Append to day2/lab6_ship/grade.py."""

BAND_FLOORS = (40, 50, 60, 75)
MAX_GRACE = 2


def grade_with_grace(marks):
    """Return (letter, grace_used). Grace lifts marks into the next band only."""
    letter = grade(marks)
    for floor in BAND_FLOORS:
        need = floor - marks
        if 0 < need <= MAX_GRACE:
            return grade(marks + need), need
    return letter, 0


def class_report_with_grace(marks_by_student):
    """Return {student: {"marks", "grade", "grace"}}."""
    report = {}
    for name, m in marks_by_student.items():
        letter, g = grade_with_grace(m)
        report[name] = {"marks": m, "grade": letter, "grace": g}
    return report
