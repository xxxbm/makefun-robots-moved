"""The robots moved in: one-line joke. Writes the line to /output/entry.txt."""
from pathlib import Path
LINE = "The robots did not take over with lasers; my vacuum started judging my crumbs, my kettle gives life advice, and now I ask the fridge for permission to snack."
MAX_CHARS = 199
def write_line(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")
def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
