"""One Packet, One Genius Upgrade — make.fun entry.

Writes exactly one sentence to /output/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Whisk a spoonful of yuzu kosho into the broth and the noodles turn "
    "electric, citrus heat blooming over the steam as each "
    "strand tastes like a Fukuoka ramen bar at midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
