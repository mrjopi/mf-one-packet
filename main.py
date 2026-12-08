import os

ENTRY = "Swirl a spoonful of black garlic oil through the broth until it turns glossy and dark, its smoky, almost-burnt perfume lifting the noodles from dorm-room packet to ramen-shop bowl."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 180, "entry must be 1-180 characters"

if __name__ == "__main__":
    main()
