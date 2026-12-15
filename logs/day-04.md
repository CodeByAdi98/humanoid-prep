# Day 4 · Mon 14 Dec 2026 · Python: functions, modules, errors
(Build finished Tue 15 Dec morning)

## Weak spots (carry forward)

### 1. New object vs changed object (names and mutability: Revise)
- `a = a + [3]` builds a NEW list and moves only label `a`; `b = a` from before still sees `[1, 2]`
- `x.sort()` changes x in place and returns `None`; `sorted(x)` returns a new list
- `s.replace(...)` / `s.upper()` return a new string; the original never changes
- A tuple fixes WHICH objects its slots point to, not their contents:
  `t = (1, [2, 3]); t[1].append(4)` works → `(1, [2, 3, 4])`

### 2. A function call turns into its return value where it's written
- used directly: `print(deg_to_rad(90))` → `print(1.5708)`, no label needed
- alone on a line: `deg_to_rad(90)` → the value is lost
- with a label: `rad = deg_to_rad(90)` → kept for later
- no `return` in the function → the call gives `None`

### 3. Defaults and positional arguments
- `f(5, 10)` with `def f(x, scale=2)`: the 10 fills `scale` and overrides the default
- positional arguments first, keyword arguments after

### 4. Scope
- Labels created inside a function vanish when it ends; get values out with `return`
- `print(total)` outside `reach()` → NameError

### 5. `if __name__ == "__main__":`
- Lines under it run only when the file is started directly (bench test),
  and stay silent when another file imports it
- Python sets `__name__` automatically; `__` marks names that belong to Python

### 6. Error handling: raise vs try/except
- `raise` = the inspector inside a function: refuses impossible input (lo > hi, negative link)
- `try`/`except` = the manager in the calling code: decides what to do instead
- On an error, Python JUMPS from the failing line straight to `except`
- Only catch errors you have a recovery plan for; let all others crash with a traceback
- Keep `try` blocks small: only the line expected to fail (otherwise other bugs get mislabelled)
- Never quietly "fix" impossible input (e.g. `abs()` on a negative length): refuse it or leave it
- `raise` ends the function immediately; lines after it never run

### 7. Files and folders
- `mkdir` makes FOLDERS only; for a file use `code <file>` (created on first save)
- `code a.py b.py` may open only the first; open the second separately

### 8. Feature branches and why main is locked (Day 1 weak spot): understood, used in 4 PRs

## Recall
- Day 2 quiz: 5/10 (misses: a = a + [3], x.sort() returns None, single index vs slice,
  tuple holding a list, a 1 × 2 arithmetic slip)
- Git: PR for the Day 2 log, all 7 steps

## Learn
- Part 1, functions: def, return vs print, defaults, keyword arguments, returning several values,
  scope. Check: 1.5/4
- Part 2: modules and import, `__name__ == "__main__"`, exceptions (try/except/raise),
  reading tracebacks bottom-up, recognising *args/**kwargs. Check: 3/5
  (Q5 was the REPL empty-line rule)

## Build
- `python/arm_utils.py`: deg_to_rad, rad_to_deg, clamp (4 outcomes, raises on lo > hi),
  reach (max l1 + l2, min abs(l1 − l2), raises on negative length); bench test under
  `__name__ == "__main__"` incl. both raise paths
- `python/main.py`: imports arm_utils, clamps commanded angles with a small try/except
  and `continue`, reach with tuple unpacking, deliberate clamp(50, 90, 0) test
- Merged via PR (branch `arm-utils`), Tue 15 Dec

### Break-it results
- a) NameError: "name 'angel' is not defined". A misspelled variable; the bug is in
  main.py line 10, where `angel` is used instead of the loop variable `angle`.
- b) TypeError: "'<' not supported between instances of 'str' and 'int'". `clamp` compared
  text with a number. It crashed in arm_utils.py line 16, but the real bug is the data in
  main.py line 5 (`"100"` as a string). First attempt: with the print inside `try`, this was
  caught as a ValueError and mislabelled "rejected". Lesson: keep `try` blocks small.
- c) ModuleNotFoundError: "No module named 'arm_util'". Python found no file with that
  name; the bug is the misspelled import in main.py line 1.

## Time
- Mon: about 6 h 45 m focused; long midday break; the build started at 20:16.
- Tue: about 2 h finishing the build, break-it and PR.

## Self-rating against the gate rules
- Functions (def, return, arguments, scope): Revise (call-turns-into-value and defaults needed re-explaining)
- Modules and `__name__ == "__main__"`: Revise (using the pattern correctly; the mechanism still feels unclear)
- Error handling (raise, try/except): Revise (clicked through the experiments, not yet automatic)
- Reading tracebacks: Move on (read all three break-it tracebacks correctly, incl. the two-file one)
- Git PR cycle: Move on (four clean cycles without the card)

## In my own words
Error handling was the hardest part of the day. What made it click was my own experiment:
the same bad limits crashed outside the `try` and were caught inside it, so `raise` is the
logic and `try` is just the net around the calls that use unknown inputs. I'm treating
`if __name__ == "__main__":` as a fixed pattern for now: it keeps bench tests silent when the
file is imported. Seeing max and min reach as the arm stretched out and folded back made
`reach` obvious. Git now feels routine.