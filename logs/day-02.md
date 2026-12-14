# Day 2 · Sat 12 Dec 2026 · Python: names, mutability, collections
(Build finished Mon 14 Dec morning)

## Weak spots (carry forward)

### 1. String methods don't change the string
- Wrong: `name.upper()` then expecting `name` to be `"ELBOW"`
- Right: `name = name.upper()`
- Why: strings are immutable. The method builds a NEW string and hands it back; if I don't
  catch it with `=`, it's thrown away. (Lists are the opposite: `joints.append(x)` changes
  the list itself and returns `None`, so never write `joints = joints.append(x)`.)

### 2. A single index gives an item; a slice gives a list
- `a = [5, 10, 15, 20, 25]`
- `a[-1]` → `25` (the item) · `a[-1:]` → `[25]` (a list holding one item)
- Rule: a colon `:` inside the brackets means a slice, and a slice is always a list.

### 3. Chained lookups read left to right
- `limits = {"elbow": (0, 135)}` → `limits["elbow"][1]` → `135`
- Step 1: `limits["elbow"]` gives the tuple `(0, 135)`. Step 2: `[1]` takes its second item.
- Each `[...]` acts on whatever the part to its left produced.

### 4. Looping over a dict gives only the keys
- Wrong: `for name, (lo, hi) in joint_data:` → `ValueError: too many values to unpack`
- Right: `for name, (lo, hi) in joint_data.items():`
- Why: without `.items()` each pass gives just the key, e.g. the string `"shoulder"`,
  which Python tries to split letter by letter.

### 5. `print()` is an action, not a value
- Wrong: `f"{print('narrow') if span < 130 else print('')}"`
  → "narrow" appears on its own line ABOVE the row, and the row ends in `None`
- Right: `f"{'narrow' if span < 130 else ''}"`
- Why: a `{ }` blank in an f-string must be filled with a value. `print` shows text
  immediately and gives back nothing (`None`).

### 6. Collect first, print once
- Wrong: a `print` inside the loop → one "Narrow joints" line per joint
- Right: first gather into a container (`narrow = {name for ... if ...}`), then ONE `print`
  after the loop: `f"Narrow joints: {', '.join(sorted(narrow))}"`
- Why: anything indented inside a loop repeats on every pass. Sets have no order, so
  `sorted()` is needed before printing.

### 7. f-string details
- Characters outside `{ }` print exactly as typed: `f"[{x:>7.2f}]"` keeps the brackets.
- `.2f` rounds: `7.256` → `7.26`, not `7.25`.
- Text left-aligned (`<`), numbers right-aligned (`>`), so decimal points line up.

### 8. Don't use built-in names as variable names
- Avoid `min`, `max`, `list`, `dict`, `sum`, `type` as labels.
- Why: they are Python's own functions; reusing the name hides the function for the
  rest of the script. Use `lo`/`hi` or `min_deg`/`max_deg`.

### 9. Git: pull before branching
- Step 1 (Sync) is `git switch main` AND `git pull`. On Day 2 I skipped the pull.
- Why: "up to date with 'origin/main'" only compares with the last-known bookmark,
  not with GitHub right now. Only `pull` (or `fetch`) actually checks GitHub.

## Recall (Git)
PR cycle for the Day 1 log: all 7 steps, except the pull in step 1.

## Learn
- Names are labels on objects; `b = a` shares one object, `.copy()` makes a new one;
  `is` asks "same object?", `==` asks "same contents?"
- Mutable (list, dict, set) vs immutable (int, float, str, tuple)
- The four collections and when each fits; slicing as cuts on a ruler; comprehensions
- f-string format specs (alignment, width, decimals); `if`/`elif`/`else`, `for`,
  `range`, `enumerate`, `while`
- REPL predictions: part 1 4/5, part 2 4.5/5 → 8.5/10 (target 8/10 met); part 3 2/4
- Predicted my September `week-02/day01.py` output correctly

## Build
- `python/joint_table.py`: dict of (min, max) tuples, degrees and radians, aligned table,
  `narrow` flag, summary line via set comprehension + `sorted()` + `join()`
- `python/data_structures.md`: why dict, tuple, set, and when a list
- Merged via PR (branch `joint-table`), Mon 14 Dec
- Bugs met and fixed: file names with a trailing space (found with `ls -b`); VS Code tab
  saving under the old name (rename inside VS Code with F2); missing `.items()`;
  `print` inside an f-string blank

## Time
- Sat: about 7 h focused, spread over 09:18–22:42 (long gaps). The build started at 18:46,
  when I was already tired.
- Mon: about 50 min to finish the build and PR.
- Change from now on: do the Build block right after a break, never as the last thing in the day.

## Self-rating against the gate rules
- Names and mutability: Move on (confident today; Day 4 and Day 6 Recall and Gate 1 will confirm it sticks)
- Collections and slicing: Move on (same retest)
- f-strings and control flow: Move on (same retest)
- Git PR cycle from memory: Revise (two full cycles done; one skipped pull; improving each repeat)

## In my own words
Why `git pull` must come before deleting a merged branch clicked well. Mutability of data
types is clear now. Comprehensions and loops are well understood; the remaining detail is
sequencing, such as where a `print` goes relative to a loop. Nothing feels really shaky right now.