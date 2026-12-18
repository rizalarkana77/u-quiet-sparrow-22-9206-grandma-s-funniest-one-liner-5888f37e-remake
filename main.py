#!/usr/bin/env python3
"""One message from Grandma, delivered exactly as she typed it.

The whole entry is a single sentence of marital jiu-jitsu: Grandpa
hides the hearing aids to win, and Grandma serenely discovers that
silence is the better trophy. Nothing else is printed, ever.
She would add a casserole recipe, but the brief forbids it.
"""

JOKE = (
    "Sweetie, Grandpa hid my hearing aids to win an argument. "
    "Now I can't hear him lose, and honestly? Bliss. Love, Grandma"
)

assert JOKE.count("\n") == 0, "Grandma sends one line, not two"
assert len(JOKE) <= 120, f"too long for one text: {len(JOKE)}"

if __name__ == "__main__":
    print(JOKE)
