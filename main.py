import os
from pathlib import Path

LINE = 'His first draft said, "I think I messed this up"; by the twelfth, I had helped him turn it into "Per my last email."'


def check(line: str) -> None:
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_bytes((LINE + "\n").encode("utf-8"))
    tmp.chmod(0o644)
    os.replace(tmp, target)
    if target.read_bytes() != (LINE + "\n").encode("utf-8"):
        raise OSError("written entry does not match the intended bytes")


if __name__ == "__main__":
    main()
