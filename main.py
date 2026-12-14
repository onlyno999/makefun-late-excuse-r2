import os

# Revised: tighter cat negotiation, snooze promise as the turn.
text = (
    "Sorry I'm late — the neighbor's cat sat on my keys and wouldn't move "
    "until I formally promised to stop negotiating with the snooze button."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
