import os
# Revised: triple escalation (reindeer, GPS, elves) in Santa's voice, one line.
TEXT = "Sorry — the reindeer unionized, the sleigh GPS kept 'recalculating' over your roof, and the elves labeled every box 'miscellaneous (good luck).'"
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
