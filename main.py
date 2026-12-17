# Creative angle: courtroom defense in the pillow's own voice - the pillow
# actively tried its one wake-up trick (the cold side) and got punished
# with a tighter hug for it.

TEXT = "Your Honor, I flipped to my cold side three times to wake him — he called it an upgrade, hugged me tighter, and overslept. I'm the victim here."

assert "\n" not in TEXT
assert len(TEXT) <= 160, len(TEXT)

if __name__ == "__main__":
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
