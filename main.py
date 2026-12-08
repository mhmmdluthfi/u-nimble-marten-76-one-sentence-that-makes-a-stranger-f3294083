import os

SENTENCE = "Somewhere right now, a grandmother has paused mid-watering in her garden to wave at a passing train, and the driver, who had been hoping all morning that somebody would, answers with two happy blasts of the horn."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
