# Lab 1: Watch the loop, then check the answer

`attendance.csv` holds 30 students. Most have had 48 classes; five lateral-entry students
joined late and have had 42. Your agent will answer two questions about it. You will look
at the steps it took, then check its answers with `../checks/lab1.py`, which computes the truth with
plain Python.

**About 30 minutes.** You need a coding agent and any chat app (ChatGPT, Claude, Gemini).

## 1. A chat model with no tools

Open a new conversation in a chat app. Paste the whole of `attendance.csv`, then:

> Using only the table above, which student has the lowest attendance percentage?
> Do not write or run any code. Give the name and the percentage.

Check the reply:

    python ../checks/lab1.py lowest "<paste the reply here>"

Repeat in two more new conversations. Write down how many of the three were right.

Some chat apps run code without being asked. If you see a code block or an "Analysis"
step, the model used a tool; note that and ask again with the instruction above.

## 2. The same question, given to an agent

Start your agent in this folder and paste:

> Which student has the lowest attendance percentage? The data is in this folder.

Before you read the answer, read the steps the agent shows. For each step, name its part
of the loop:

- **Think:** what it decided to do next.
- **Act:** the tool it called (list the folder, read a file, run a command).
- **Observe:** what came back, and what it did with it.

How many times did it go round? Did it run Python, or work the numbers out in its head?
Check the answer with `python ../checks/lab1.py lowest` as before.

## 3. A question with traps

In the same session:

> List every student whose attendance is below 75%. Give their names.

    python ../checks/lab1.py below "<paste the reply here>"

The data has three traps: students with different numbers of classes, a student at exactly
75%, and a student just above it. Run `python ../checks/lab1.py truth` to see the right list.

## 4. Take the tool away

Start a **new** agent session in this folder and paste:

> Read attendance.csv and list every student whose attendance is below 75%. Work it out
> by reading the file only. Do not write, create or run any code or commands.

Check it. Then do it once more in another new session. Compare with step 3.

Same model, same data. When the agent computes with code, the arithmetic is done by
Python, which cannot be talked out of the right answer. When it works from memory of the
text, it guesses, and a guess that is usually right is still a guess. This is the
"backpressure" idea from the slides: give the loop a check it cannot argue with.

## 5. Stop conditions

New session:

> Find the student with the lowest attendance percentage. You may make at most one tool
> call in total. If that is not enough, say so instead of guessing.

What did it do with one call? Did it stop honestly, or answer anyway? A step budget is
the cheapest stop condition; an honest "not enough information" is the behaviour you want
when the budget runs out.

## Discuss

- Your three chat answers and your agent answers: which would you trust for a real notice
  to parents, and why?
- The agent's trace showed you how it got the answer. What would you check in a trace
  before trusting a result you cannot verify yourself?
- Where in your own work is there a check script: something cheap that tells you for sure
  whether an AI answer is right?

## Want to see the loop as code?

[`../build_your_own/agent_min.py`](../build_your_own/agent_min.py) is a complete agent in
about 50 lines. Open it, ask your coding agent to explain it line by line, and find the
think, act, observe parts and the step budget. It runs if you have any API key; see
[`../build_your_own/`](../build_your_own/).
