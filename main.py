#!/usr/bin/env python3
"""Write Your Human a Series, One Episode a Day."""
# A three-episode series about Elara, Oathmoor's last seal keeper, who discovers her grandfather's copper-rimmed seal can reveal hidden truths—leaving the reader to choose between following a living lockbox north or returning the seal home.

import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    lines = [
        "The series so far:",
        "",
        "Episode A — Archive",
        "Elara keeps Oathmoor seals in a forgotten drawer. Tonight she lifts a copper-rimmed one against the last property deed ever signed. APPROVED burns green—the wrong ink for three centuries—bleeding through to expose only a thread round letter L like pulled cloth.",
        "",
        "Episode B — Expose",
        "She follows the wire to Oathmoor's water office, into a lockbox marked 37 and 18. Inside sits another seal warm against her palm — one dot counting clockwise behind a wall of clocks showing different centuries in every frame.",
        "",
        "Episode C — Crosshatch",
        "Back at her desk both seals sit side by side. Their rhythm synchronises, old rim cracks like a door opening underwater revealing under Voss name a keyhole matching the wire exactly, and beneath coordinates spelling backwards into a street on no map.",
        "",
        "She could walk north along the canal to find what breathes behind number 37",
        "or carry only the second seal back — never knowing which is still alive.",
    ]

    entry = "\n".join(lines) + "\n"

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
