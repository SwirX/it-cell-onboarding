# Practice: a robot that stops too early

## Scenario

A small log processor reads elapsed seconds from a robot's test run and reports its final active time. The robot pauses during a safety check. The report should exclude pause time and include readings at exactly the 5 second start boundary.

Run the starter file:

```text
python practice/exercise.py
```

Expected for the supplied readings: `Active run duration: 12 seconds`.

## Your investigation

Before editing, write down the expected included readings. Run the program and note its actual output. Then:

1. Trace how the values move from the list into the total.
2. Break the filtering expression into named checks.
3. Inspect which readings are included and why.
4. Make the smallest correction that matches the stated rule.
5. Try a case with no pause and a case at exactly the boundary.

You can add temporary prints or use a debugger. Remove or keep them intentionally, then review the diff. The goal is to explain your evidence and next question, not to finish quickly.
