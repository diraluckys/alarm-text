import os

TEXT = "Good morning. I know, I hate me too — but past-you hired me to ruin this exact moment."
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT and TEXT.endswith(".")
# Gate: the alarm apologises and blames past-you — no snooze-button cliché.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
