import os

# One-line dating bio, written by the vacuum itself: 103 characters.
ENTRY = "Swipe right: I always come back, I clean up nice, and I only ate one sock. Okay, two. It was delicious."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
