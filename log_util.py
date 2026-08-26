# log_util.py
# Minimal logger for KM-Waechter. Modernized 2025.

import time

LOG_LINES: list[str] = []   # module-level buffer; cleared by flush_log after each run


def log(message: str) -> None:
    """Append a timestamped line to the in-memory log and echo it to stdout."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def flush_log(path: str) -> None:
    """Write all buffered log lines to the given file (append mode) then clear the buffer."""
    with open(path, "a") as f:
        for line in LOG_LINES:
            f.write(line + "\n")
    LOG_LINES.clear()
