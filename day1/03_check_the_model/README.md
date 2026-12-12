# Day 1, Lab 3: Prompt well, then check the output with code

Use any chat app you already have: ChatGPT, Claude, Gemini, or another. You will write a
structured prompt, then check two kinds of output with small Python scripts instead of
trusting them: references, and fields extracted from a notice.

**About 40 minutes.** You need a chat app and Python 3 (no packages). The reference check
needs an internet connection.

No Python on your machine? Open a new notebook at [colab.research.google.com](https://colab.research.google.com),
run `!git clone https://github.com/Allen-Saji/fdp-ai-labs` and `%cd fdp-ai-labs/day1/03_check_the_model`,
then run each command below with a `!` in front.

## 1. Task, context, output

In a new conversation, send the vague version:

> Write a message about low attendance.

In another new conversation, send the version with the three parts from the slides:

> Task: write a message to parents of students with low attendance.
> Context: second-year B.Tech, attendance below 65 percent, internal exams start 4 January,
> parents should contact the class advisor, Prof. Kulkarni, on 020-2555-0147.
> Output: polite and formal, under 120 words, plain text, no placeholders.

Which reply could you send without rewriting? Count the placeholders like `[Name]` in the
first one. Everything the model had to guess, it guessed generically.

## 2. References: do they exist?

New conversation. If your chat app has a web search toggle, turn it off for now.

> List 5 peer-reviewed papers on using large language models in programming education.
> One per line, in exactly this form: Title | DOI

Copy the five lines into a new file called `papers.txt` in this folder, then:

    python verify_dois.py papers.txt

The script looks up each DOI in Crossref and DataCite, the registries that issue them, and
compares the real title with the claimed one. A DOI that does not exist, or belongs to a
different paper, is a hallucination: fluent, specific and wrong.

Now turn web search on (or use a search-backed tool such as Perplexity or Google AI Mode),
ask again in a new conversation, and check again. What changed?

## 3. Structured output: fields a program can use

New conversation. Paste this prompt, then the contents of `notice.txt`:

> Extract these fields from the notice below as one JSON object: topic, speaker,
> date (YYYY-MM-DD), time (24-hour HH:MM), venue, audience, register_by (YYYY-MM-DD),
> and problems (a list of anything in the notice that is unclear or inconsistent).
> Reply with the JSON only.

Save the reply in a new file called `fields.json`, then:

    python check_fields.py fields.json

Read the last lines of its output closely. Real notices contain mistakes, and this one
does. A model asked for a date will usually give you a date. Whether it tells you the
source was wrong depends on whether you asked, and even then it may not.

## 4. Fast versus thinking (optional)

If your chat app lets you choose a fast mode and a thinking (reasoning) mode, ask both:

> A train leaves Pune at 21:40 and reaches Nagpur at 11:05 the next day, with the clocks
> unchanged. How long is the journey? Answer in one line.

The answer is 13 hours 25 minutes. Compare the time each mode took and whether each was
right. Thinking mode spends more output tokens, which is why the same question costs more
on it.

## What to take away

- Specific prompts get specific answers. The model fills every gap with something generic.
- Treat references, dates and numbers as drafts until code or a source has checked them.
- Ask the model to report problems with its input, then check that it did.
