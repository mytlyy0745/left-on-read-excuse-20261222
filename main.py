import os

LINE = "I saw your message, wrote a flawless reply in my head, enjoyed the relief of having answered, and learned three days later that my thumbs never got the memo."

assert LINE == LINE.strip()
assert "\n" not in LINE
assert len(LINE) <= 240

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
