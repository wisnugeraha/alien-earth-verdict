"""One-Star Earth: An Alien's Verdict.

A disappointed alien tourist files a one-star review of planet Earth,
complaining about the Wi-Fi before delivering the verdict. Exactly two
sentences, 182 characters.
"""

ENTRY = "The Wi-Fi dies every time it rains, and the locals just shrug like weather-based internet is normal. One star — I crossed three galaxies for this, and my ship's hotspot works better."

MAX_CHARS = 250

assert 1 <= len(ENTRY) <= MAX_CHARS
assert ENTRY.strip() == ENTRY

try:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
