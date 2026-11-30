"""Defend Your Weirdest Food Combo in One Line.

Entry: a one-sentence defense of soy sauce drizzled over vanilla ice
cream. The argument runs on flavor logic, not shock value: soy sauce is
salty and umami-rich, so on cold vanilla it behaves like salted caramel
with a worldlier backstory -- the chill tames the salt, the umami deepens
the vanilla, and the first spoonful turns a skeptic into a convert.
"""

import os

# The defense: salted caramel that studied abroad. One sentence, no
# trailing newline, so the file holds exactly the line the judge reads.
LINE = (
    "Soy sauce on vanilla ice cream is salted caramel that studied "
    "abroad: the cold tames the salt, the umami gives vanilla a secret, "
    "and one spoonful turns every skeptic into a second helping."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
