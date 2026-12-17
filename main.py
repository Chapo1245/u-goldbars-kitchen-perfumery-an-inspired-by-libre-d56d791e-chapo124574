import os

ENTRY = """Free at the Kitchen Table - an original inspired-by Libre blend (not the proprietary formula), for one 10.00g spray bottle. Use fragrance oils and a 0.01g scale.
TOP: lavender 0.30g, mandarin 0.25g, blackcurrant 0.10g, petitgrain 0.15g.
HEART: lavender 0.20g, orange blossom 0.25g, jasmine 0.15g.
BASE: musk 0.20g, vanilla 0.15g, cedar 0.10g, ambergris accord 0.05g.
Add perfumer's alcohol 8.10g (total 10.00g).
Tare a clean glass, mix base, heart, then top; swirl, add alcohol, funnel into bottle, cap, shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily week one, then rest 2 days: bright lavender-citrus first, warm vanilla-musk last.
Patch test: spray once inside your elbow, wait 24 hours, and do not wear it if redness or itching appears."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
