import os
from pathlib import Path

LINE = "Rating: 3/5 — strong communication (talks to me daily), weak follow-through (water monthly); area for improvement: sunlight is not a surprise bonus."

assert 1 <= len(LINE) <= 199
assert "\n" not in LINE

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
