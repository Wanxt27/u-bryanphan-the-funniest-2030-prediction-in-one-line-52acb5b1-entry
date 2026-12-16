"""Write one funny, realistic 2030 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, a drone will deliver pizza in nine minutes, "
    "but the group chat will still need three days to choose a topping."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line would miss the 1-160 character gate."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"line is {len(text)} characters, gate is 1-160")
    if not text.strip():
        raise ValueError("line is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    payload = LINE + "\n"
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        if fh.read() != payload:
            raise ValueError("readback does not match the line written")


if __name__ == "__main__":
    main()
