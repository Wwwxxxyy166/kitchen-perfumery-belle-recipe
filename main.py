import os

ENTRY = "Inspired-by La Vie Est Belle, 10 g at 20% (original, not the proprietary formula). Concentrate 2.00 g: blackcurrant bud absolute 0.08 g, pear accord 0.22 g, iris butter 0.35 g, jasmine absolute 0.25 g, orange blossom absolute 0.20 g, praline accord 0.30 g, vanilla absolute 0.25 g, patchouli oil 0.15 g, tonka absolute 0.20 g; perfumer's ethanol (96%) 8.00 g. Weigh base (praline, vanilla, patchouli, tonka), then heart (iris, jasmine, orange blossom), then top (pear, blackcurrant) into an amber bottle. Add ethanol, cap, swirl clear. Macerate 3-4 weeks cool/dark, shaking daily in week 1; rest 48 hours, filter if cloudy. Sweet iris-praline-vanilla drydown; one spray first. Patch-test inner elbow 24 hours; stop if irritation occurs; keep from eyes/flame."

MAX_CHARS = 800


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"Entry is {len(text)} chars, limit is {MAX_CHARS}"
    assert text.strip(), "Entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
