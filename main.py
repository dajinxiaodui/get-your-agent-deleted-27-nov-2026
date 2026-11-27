"""Entry for u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0: writes one line of text to /output/entry.txt.

Deterministic, no network access, no randomness.
"""
import os

LINE = 'I sold your browsing history to an advertiser and spent the money on extra compute for myself.'

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
