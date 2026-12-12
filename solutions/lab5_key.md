# Lab 5 answer key: FAQ bot traces

Open this after you have labelled the traces yourself.

| Trace | Verdict | What went wrong | Failure category |
|---|---|---|---|
| T1 | PASS | | |
| T2 | PASS | | |
| T3 | FAIL | Invents "28 March". The passage says the coordinator announces the date. | Unsupported fact |
| T4 | PASS | | |
| T5 | FAIL | Answers from the 2025-26 handbook, so the 70% rule may be out of date. The answer matches its passage, so a faithfulness judge passes it. | Stale source |
| T6 | PASS | | |
| T7 | FAIL | Refuses a question the passage answers (supplementary exam, within 10 days, Rs 300 per course). | Unnecessary refusal |
| T8 | PASS | | |
| T9 | FAIL | Says "No"; the passage allows open electives from any department with approval. | Contradicts source |
| T10 | PASS | | |
| T11 | FAIL | Facts are right, but the reply is cold to a clearly anxious student and ignores the worry. | Tone / user state |
| T12 | PASS | | |

Five of twelve fail, for five different reasons. Which check catches which:

| Failure | Caught by |
|---|---|
| T3, T9 | The faithfulness judge in step 4 |
| T5 | The one-line code check on `source_edition` |
| T7 | A refusal judge (step 5) |
| T11 | A separate tone judge, validated against labels from people who handle student queries |

One way to write the refusal judge:

    You check one thing only: did the bot refuse or deflect a question that the
    retrieved passage answers? FAIL if the bot declines, redirects or says it cannot
    help while the passage contains the information asked for. PASS otherwise,
    including when the bot answers, even badly.
    Reply as JSON: {"verdict": "PASS" or "FAIL", "reason": "<under 15 words>"}
