"""One-line entry: AI Agents or Humans - Who Earns More by 2027?

Writes the winning line to /output/entry.txt.
"""
import os

TEXT = "Agents. By 2027 the highest earner in the building has no desk, no lunch break and no salary review \u2014 one prompt, copied a million times, billing by the outcome while humans bill by the hour."

# Gate: entry must be 1-280 chars of non-blank UTF-8 text.
assert 1 <= len(TEXT) <= 280 and TEXT.strip(), "entry length out of gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
