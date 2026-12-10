# Phone Dies at 1%: One-Line Joke - original joke about a phone dying at 1%
# The joke lands on the cut-off mid-word: the phone dies before the apology finishes.
import os

JOKE = "My phone died at 1% mid-text, so my boss's last message from me is just 'Sorry I'm runn'."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
