import os

# One cookable line: kombu chicken broth, noodles kept separate
# so they stay springy, and a knob of butter melted in at the end
# is the small trick that makes the bowl taste like a shop's.
LINE = (
    "Simmer chicken stock with kombu, ginger, garlic, soy and miso 20 min; "
    "cook noodles separately 2 min, add egg, scallions, nori; "
    "finish with a knob of butter."
)

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The gate allows at most 200 characters; fail loudly here
# rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 200, len(LINE)
assert LINE.endswith("."), "recipe ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
