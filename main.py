# Angle: the pillow as a wrongly accused accomplice — it has no hands, no
# alarm, and no authority, yet gets blamed for a decision its owner made
# out loud. The defense rests on that helpless, squishy job description.

TEXT = (
    "I plead innocent: you ignored three alarms, hugged me, and whispered "
    "'five more minutes' — I'm stuffed with feathers, not your parole officer."
)

assert "\n" not in TEXT
assert len(TEXT) <= 160, len(TEXT)

if __name__ == "__main__":
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
