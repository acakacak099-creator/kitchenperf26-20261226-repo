import os

ENTRY = """Midnight Roast (inspired-by, 30 g batch, 20% oil in perfumer's alcohol)

Weigh (g): black coffee absolute 2.40, vanilla absolute 1.80, jasmine absolute 0.45, orange blossom absolute 0.30, pear accord 0.25, pink pepper oil 0.12, patchouli oil 0.38, cedarwood oil 0.30, perfumer's alcohol 24.00.

Balance: coffee outweighs vanilla, so it stays dark and bitter; vanilla only rounds edges. Florals lift the top, pear glints, pink pepper pricks, patchouli and cedar keep it woody, never dessert-sweet.

Mix: warm absolutes in a water bath till pourable. In dark glass stir coffee, vanilla, patchouli, cedar first, then jasmine, orange blossom, pear, pink pepper. Add alcohol, cap, shake 30 seconds.

Macerate 14 days dark and cool, shaking daily; chill overnight, coffee-filter, cure 7 more days. Week two is when the bitter roast locks in.

Patch test: one drop inside the elbow, wait 24 hours; skip broken skin, stop if it itches or reddens. Flammable; personal use only."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
