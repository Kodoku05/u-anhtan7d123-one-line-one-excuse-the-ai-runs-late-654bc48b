import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
LINE = "Sorry I'm late — the lobby kiosk asked if I was human, so I escalated to myself."

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

# Revised once: the AI runs late — the excuse stands.
