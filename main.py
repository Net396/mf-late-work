"""Entry: the funniest excuse for being late to work.

One line, written to entry.txt in the output directory.
Ridiculous yet sayable to a manager: the alarm clock
organized, and both parties benefited.
"""
import os

# Revised: 'for both of us' sells the negotiated settlement.
# Second pass: 'unionized overnight' is the freshest angle here.
TEXT = (
    "Sorry I'm late: my alarm clock unionized overnight and "
    "negotiated a later start for both of us."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 280, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
