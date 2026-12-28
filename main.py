import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Entry: the coffee machine's funniest one-line excuse for being slow
# on Monday, in its first-person voice, for the make.fun bounty.
SENTENCE = "I'm not slow, I'm buffering — it's Monday, my boiler needs its own coffee first, and these beans are still emotionally back in Sunday, refusing to grind."


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, os.path.basename(OUTPUT_PATH))
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
