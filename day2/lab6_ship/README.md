# Lab 6: Plan, test first, build, ship

The exam cell wants a grace-marks feature. `SPEC.md` says exactly what it must do. You will
take it from spec to commit the way the slides described engineers working with agents:
plan before code, tests before implementation, and acceptance tests the builder never
saw.

The acceptance tests are in `../checks/lab6_acceptance.py`, outside this folder. The exam
cell wrote them from the spec. Do not show them to your agent until step 4.

**About 45 minutes.** Use one agent session for steps 1 to 3, inside this folder.

Before you start, read `SPEC.md` yourself and note the cases you would test. If you have
never used git on this machine, give this clone a name to commit with:

    git config user.name "Your Name" && git config user.email "you@example.com"

## 1. Plan, with no code

Use plan mode if your agent has one (Claude Code: press Shift+Tab until it shows plan
mode). Otherwise the prompt alone does it:

> Read SPEC.md and grade.py. Propose a plan to implement the spec: the functions, the edge
> cases, and the tests you will write. Do not change any files yet.

Compare its edge cases with yours. Did it catch 75 (already A, no grace), the cap at 100,
and invalid marks? Push back on anything missing or vague before you approve. The cheapest
moment to fix a misunderstanding is before any code exists.

## 2. Tests first

> Write tests for the spec in tests/test_grace.py. Run them and confirm they fail because
> the feature does not exist yet. Do not implement the feature.

Read the tests. Do they encode the spec's examples exactly: `73 -> ("A", 2)`,
`74 -> ("A", 1)`, `72 -> ("B", 0)`, `38 -> ("D", 2)`, `75 -> ("A", 0)`? A wrong test here
becomes a wrong feature in step 3, and the agent will make it pass.

## 3. Build

> Implement the spec in grade.py so that all tests pass. Do not change grade(),
> class_report() or any existing test.

When it says it is done, check for yourself:

    python -m unittest discover -s tests
    git diff

## 4. Hidden acceptance tests

    python ../checks/lab6_acceptance.py

If they all pass, move on. If not, read the failure. What did the agent's tests miss, and
did your plan review miss it too? You can now give the failure to the agent, but notice
that once it has seen the acceptance tests, they are no longer an independent check.

## 5. Ship

> Commit this change with a clear message that says what changed, written for someone
> who has not seen this conversation.

Then look at what was committed:

    git log -1 --stat
    git show HEAD -- grade.py

Only `grade.py` and the new test file should be in the commit, and `grade()` should be
unchanged. To do the lab again later: `git reset --hard HEAD~1`.

## Discuss

- Where did you, not the agent, add the most value: the plan review, the test review, or
  the acceptance check?
- The slides said "None of these are AI ideas." Which software engineering habits did this
  lab rely on? Which of them do your students learn, and when?
- Your students will build with agents whether or not you allow it. What would an
  assignment look like that rewards the plan and the tests, not only working code?
