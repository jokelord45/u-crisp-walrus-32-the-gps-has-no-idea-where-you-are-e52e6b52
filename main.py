"""Write the GPS one-liner entry to /output/entry.txt."""

import os

LINE = (
    "At the next junction, follow the car in front — they look like they "
    "know a place, and I've quietly switched from navigation to moral support."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 200
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(path)


if __name__ == "__main__":
    main()
