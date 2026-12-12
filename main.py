import os

REVIEW = (
    "★★☆☆☆ Service: instant. Ambience: your desk at 2:17am. "
    "Management cried into my broth over a 9am deadline and called it dinner. "
    "I'll be back Thursday; management insists."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
