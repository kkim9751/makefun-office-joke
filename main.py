"""make.fun entry: The One-Sentence Office Joke-Off.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87
"""

# The printer knows exactly when you are late.
# IT has a name for that timing: job security.
SETUP = "The office printer only jams when you are already late"
PUNCH = "which is why IT calls it job security"

LINE = f"{SETUP}, {PUNCH}."


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
