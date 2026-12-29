# Debugging: make the problem smaller

Debugging is an investigation. You do not need to guess the right fix immediately; you need evidence that makes the next step clearer.

![A repeatable path from expected behavior to verified correction.](../assets/debug-loop.svg)

## A repeatable loop

1. **State expected behavior.** What should the program produce for this input? Write a small example by hand.
2. **Reproduce the problem.** Run the same input and record actual output or the full error.
3. **Trace the data.** Follow where values are read, transformed, and used. Rename the idea in plain language if that helps.
4. **Split the work.** Turn a long expression into named intermediate values or small functions.
5. **Inspect evidence.** Print a focused value, use a debugger breakpoint, or compare expected and actual values.
6. **Form one hypothesis.** Predict what a specific change should do before making it.
7. **Test the hypothesis.** Change one thing and rerun the smallest reproduction.
8. **Find the root cause.** Explain which assumption or operation created the wrong result.
9. **Fix and verify.** Check the original case and at least one nearby edge case.

## Separate refactoring from fixing

Refactoring changes code structure while preserving behavior. Bug fixing changes behavior to meet the requirement. When both happen at once, it is harder to tell which edit caused an output change. First make the code easier to read without changing what it does. Then make the smallest correction and verify it.

## Example: competition scoring

The script in `examples/debugging/` computes a team's best valid run from CSV-like dictionaries. Its rule is: **a run under 10 seconds is a practice run and is excluded; among the remaining runs, select the fastest.** The original code accidentally chooses the slowest eligible run.

Compare the three files:

- `original.py` is hard to read and contains the defect.
- `refactored.py` is readable but intentionally keeps the same defect.
- `corrected.py` is readable and applies the rule.

Run each file, predict its result, then inspect the intermediate values. Notice that the refactored version's output matches the original; readability improved, behavior did not. Only the corrected version changes the result.

Try a second data set with no valid runs. What should the program report? That question helps reveal whether the requirement covers an empty eligible set.

## What to include when asking for help

Share the exact command, a small input, expected and actual behavior, the complete error, and what you already checked. Avoid pasting credentials or private team data. This lets somebody help you reason through the evidence instead of guessing for you.
