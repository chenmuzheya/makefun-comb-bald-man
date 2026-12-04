MAX_LINE_LENGTH = 199

LINE = "For $9.99, this comb turns 'staring at the mirror' back into 'styling' — the hair is gone, but the ceremony is back, and ceremony is half the look."

if len(LINE) > MAX_LINE_LENGTH:
    raise ValueError(
        f"Entry line is {len(LINE)} characters, over the {MAX_LINE_LENGTH}-character cap."
    )

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
