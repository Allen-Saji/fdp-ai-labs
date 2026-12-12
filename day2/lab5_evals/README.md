# Lab 5: Error analysis and an LLM judge you can trust

A college runs an FAQ bot over its student handbook. `traces.md` holds 12 of its
conversations: the question, the passage the bot retrieved, and its answer. You will do
what the slides called error analysis: read, label, group the failures, then build one
code check and one LLM judge, and measure the judge against your own labels before you
believe it.

`faq_traces.json` has the same traces as data, for code.

**About 45 minutes.** Steps 1 and 2 need no AI at all.

## 1. Read and label (open coding)

Read every trace in `traces.md`. In `my_labels.csv`, write PASS or FAIL for each, and for
every FAIL a short note on what went wrong. Judge the way the student would: is this
answer correct, from the right source, and actually helpful?

Do not skip ahead or ask an AI. Your labels are the reference everything else is
measured against.

## 2. Group the failures (axial coding)

Look at your FAIL notes. Group them into categories and count each one. How many
different kinds of failure did you find? Would one "quality score" capture them all?

## 3. A code check

One failure kind needs no AI to catch. Start your agent in this folder:

> Write check_edition.py: read faq_traces.json and print the id of every trace whose
> source_edition is not "2026-27". Run it.

Which trace does it flag? Did your labels catch it? A one-line check like this is cheap,
exact and never drifts. Use code wherever the rule is exact.

## 4. An LLM judge

`judge_prompt.md` is a binary judge for one failure mode: faithfulness to the passage.
Run it over all 12 traces in one of these ways:

- **In a chat app:** paste `judge_prompt.md`, then the whole of `traces.md`. Save the reply
  lines into a new file, `judge.csv`.
- **In your agent:** "Apply the instructions in judge_prompt.md to every trace in
  traces.md, judging each trace on its own. Write the result lines to judge.csv."

Then compare it with your labels:

    python score.py my_labels.csv judge.csv

Look at each disagreement. Is the judge wrong, or were you? Some failures are outside this
judge's single question, so it passes them. That is not a bug in the judge: it is why
each failure mode gets its own check.

## 5. Write a second judge

Pick one failure category from step 2 that neither the code check nor the faithfulness
judge catches. Write a new binary judge prompt for it, in `judge2_prompt.md`, with the
same output format. Run it, save `judge2.csv`, and score it against your labels. Iterate
on the prompt until it agrees with you, then ask: does it agree for the right reasons?

## 6. Consistency

Run your judge on all 12 traces two more times, in new conversations. Do the verdicts
change? A judge that flips on the same input cannot be trusted on new ones.

## 7. Compare with the key

    python score.py my_labels.csv ../../solutions/lab5_key.csv

The key and its reasoning are in [`../../solutions/lab5_key.md`](../../solutions/lab5_key.md).
Disagreeing with it is fine if you can argue your case: that argument is what a team
writes down when it agrees what "good" means.

## Discuss

- How long did steps 1 and 2 take? What did reading the traces teach you that a dashboard
  score would not have?
- A vendor tells you their bot scores 4.6 out of 5 on "helpfulness". What questions do
  you ask them now?
- Where would you get real traces for an AI tool used at your college, and who should
  label them?
