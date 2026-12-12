# Feature: grace marks

The exam cell allows up to 2 grace marks per course, used only to lift a student
into the next grade band.

Add a function `grade_with_grace(marks)` to `grade.py` that returns a pair
`(letter, grace_used)`:

- If adding 1 or 2 marks reaches the next band's lower boundary (40, 50, 60 or 75),
  add the **smallest** amount that does it, and report that amount.
- Otherwise, add nothing and report 0.
- A student already in band A gets no grace.
- Grace never takes marks above 100, and invalid marks (below 0 or above 100)
  raise `ValueError`, as `grade()` already does.

Examples: 73 -> ("A", 2), 74 -> ("A", 1), 72 -> ("B", 0), 38 -> ("D", 2), 75 -> ("A", 0).

Also add `class_report_with_grace(marks_by_student)` returning
`{name: {"marks": m, "grade": letter, "grace": g}}`.

Do not change `grade()` or `class_report()`: other code depends on them.
