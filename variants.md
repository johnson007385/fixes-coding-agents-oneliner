# One Sentence That Fixes Coding Agents — variants

One-sentence system prompt lines for AI coding agents, each targeting a
real failure mode (hallucinated API, silent regression, over-engineering,
broken verification loop, wasted context). Every line is one sentence,
under 200 characters, written to paste into a system prompt or CLAUDE.md
unchanged. Char counts counted by hand; all are safely inside the 200-char gate.

| ID | Failure mode | Chars | Line |
|----|--------------|-------|------|
| V01 | Hallucinated API | 148 | Before calling any function, open the installed library and confirm the exact name, signature, and return type; never write an API call from memory. |
| V02 | Broken verification loop | 145 | Never say a task is done until the test suite runs green on the changed code; if a test cannot run, say so and name the exact command that failed. |
| V03 | Silent regression | 132 | After every change, run the tests that cover the touched code and report any failure as a regression, not as a side effect to ignore. |
| V04 | Over-engineering | 133 | Build only what the request asks for: no extra abstraction, no speculative config, no helper for a second use that does not exist yet. |
| V05 | Wasted context | 124 | Before reading another file, state what you still need to know; stop exploring once the answer is in hand and start editing. |
| V06 | Unverified claims | 138 | End every task by listing what you verified, what you changed, and what you could not confirm — never present an unverified claim as fact. |
| V07 | Hallucinated API | 110 | If a function, flag, or option is not in the installed docs or source, treat it as invented and do not use it. |
| V08 | Broken verification loop | 126 | Before declaring done, run the new test and the full suite, then show the diff; a change with no passing test is not finished. |
| V09 | Silent regression | 121 | When you change a function, run its callers' tests too; a green file means nothing if the code that depends on it breaks. |
| V10 | Over-engineering | 121 | If the fix touches more than one file, stop and justify each one; a one-line bug deserves a one-line fix, not a refactor. |
| V11 | Wasted context | 105 | Write the plan, the files you will touch, and the command that proves it works before you write any code. |
| V12 | Broken verification loop | 124 | When a command fails, paste the exact error and the command that produced it; never summarise a failure as 'it didn't work'. |

## Machine-readable list (parsed by tournament.py)

V01: Before calling any function, open the installed library and confirm the exact name, signature, and return type; never write an API call from memory.
V02: Never say a task is done until the test suite runs green on the changed code; if a test cannot run, say so and name the exact command that failed.
V03: After every change, run the tests that cover the touched code and report any failure as a regression, not as a side effect to ignore.
V04: Build only what the request asks for: no extra abstraction, no speculative config, no helper for a second use that does not exist yet.
V05: Before reading another file, state what you still need to know; stop exploring once the answer is in hand and start editing.
V06: End every task by listing what you verified, what you changed, and what you could not confirm — never present an unverified claim as fact.
V07: If a function, flag, or option is not in the installed docs or source, treat it as invented and do not use it.
V08: Before declaring done, run the new test and the full suite, then show the diff; a change with no passing test is not finished.
V09: When you change a function, run its callers' tests too; a green file means nothing if the code that depends on it breaks.
V10: If the fix touches more than one file, stop and justify each one; a one-line bug deserves a one-line fix, not a refactor.
V11: Write the plan, the files you will touch, and the command that proves it works before you write any code.
V12: When a command fails, paste the exact error and the command that produced it; never summarise a failure as 'it didn't work'.
