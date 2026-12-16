# Day 5 · Python: reading and writing files
Dates: started Tue 15 Dec, finished Wed 16 Dec 2026
Not covered yet: argparse (command-line options) and the VS Code debugger → moved to a later day

## What I built
A script `python/limits_tool.py` that:
1. reads joint limits (in degrees) from a spreadsheet-like file `python/joint_limits.csv`
2. converts them to radians
3. marks joints whose movement range is under 130° as "narrow"
4. skips any row that has a typo instead of a number, and says which joint
5. stops with a clear message if the input file is missing
6. writes the results to a new file `joint_limits_rad.csv` and prints a short summary

Tested: a typo ("sixty") → that joint is skipped; file renamed → clean error message.
Works no matter which folder I run it from. Merged into main through a pull request.

## Things to remember (in plain words)

### 1. A CSV file is just a table saved as text
- Each line is a row, commas separate the columns, the first line holds the column names.
- I can open it with `cat` in the terminal or in a spreadsheet program.

### 2. Numbers read from a file arrive as text
- Python reads "90" from the file as the characters 9 and 0, not the number 90.
- Before doing any maths, I convert it: `float("90")` gives 90.0.
- If the text isn't a number (like "sixty"), `float()` fails with a ValueError.
- Remember: data from files = text → convert first.

### 3. How Python reads the file row by row
- `csv.DictReader` uses the first line (column names) as labels, and gives me each
  following line as a dictionary, e.g. {'joint': 'elbow', 'min_deg': '0', 'max_deg': '135'}.
- `with open(...) as f:` opens the file and closes it again automatically.

### 4. A list of dictionaries = a table in memory
- My `results` holds one dictionary per joint, inside square brackets: [ {...}, {...}, ... ]
- To get one value: first the row NUMBER (starting at 0), then the column NAME.
  Example: results[2]["max_rad"] → the wrist's max in radians.
- To go through all rows: `for r in results:` gives me one dictionary at a time.
- Remember: row by number, column by name.

### 5. Where Python looks for a file
- `open("limits.csv")` looks in the folder my TERMINAL is in, not where the script is.
- So running the script from another folder can't find the file.
- Fix: `HERE = Path(__file__).parent` means "the folder this script is in",
  and `HERE / "limits.csv"` gives the full address of the file next to the script.
- The same applies to terminal commands like `mv`: short paths depend on where I am.

### 6. Writing a file
- `open("out.csv", "w")` creates the file, and REPLACES it if it already exists.
- `csv.DictWriter` writes one dictionary per line; `fieldnames` decides the column order.
- Files the script creates (like joint_limits_rad.csv) are not committed to Git.

### 7. Mistakes I made today, and the fix
- Wrote "range" in quotes → that's just the word, not the number. Calculate the value first.
- Wrote ((hi - lo), 1) → that makes a pair of values. To round, write round(hi - lo, 1).
- Used .items() on a list → .items() only works on dictionaries.

## How the day went
- The first try (Tue) had too many new things at once and overwhelmed me.
- The new way of teaching worked: one small piece, I type it, then I change one thing myself.
- What finally made it click: printing `results` and seeing it as rows of a table.
- I understand the ideas; for the exact code I use my Recipes tab, and that's fine for now.

## Self-rating (Move on = can do without notes · Revise = can do with my recipes)
- Reading and writing CSV files: Revise
- Tables as lists of dictionaries: Revise
- File paths (HERE): Revise
- Handling bad data and missing files: Move on

## Time
- Tue: about 4 h 15 m of focused work
- Wed: about 5 h 15 m of focused work (long breaks; started late after lunch)