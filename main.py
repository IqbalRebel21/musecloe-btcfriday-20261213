"""Write one exact Bitcoin price call for next Friday, with one reason."""

import os

CALL = (
    "BTC $50,850 next Friday: Dec 18's BoJ hike is already priced in, "
    "so hedging into the 08:00 UTC $51,000 max-pain options expiry "
    "pulls spot up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(CALL)


if __name__ == "__main__":
    main()
