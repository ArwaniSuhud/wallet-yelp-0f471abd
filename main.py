import os

ENTRY = (
    "★★☆☆☆ I arrived stuffed and now hold only expired coupons: $47 of "
    "2 a.m. ramen, a meditation app unopened since March, three 'last-ever' "
    "sneaker drops. Lovely owner, no impulse control."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
