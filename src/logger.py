"""Console + file training logger and formatting helpers."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Callable, TextIO


class TrainLogger:
    """Print to console and append the same lines to output/train.log."""

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self._file: TextIO = path.open("w", encoding="utf-8")
        started = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._file.write(f"# 3-neuron training log\n# started: {started}\n\n")
        self._file.flush()

    def __call__(self, *args, **kwargs) -> None:
        text = " ".join(str(a) for a in args)
        end = kwargs.pop("end", "\n")
        kwargs.pop("file", None)
        flush = kwargs.pop("flush", False)
        print(text, end=end, flush=flush, **kwargs)
        self._file.write(text + end)
        self._file.flush()

    def close(self) -> None:
        finished = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._file.write(f"\n# finished: {finished}\n")
        self._file.close()


def format_elapsed(seconds: float) -> str:
    """Format seconds as H:MM:SS or M:SS for log footers."""
    total = max(0, int(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def eta(elapsed: float, step: int, total_steps: int) -> str:
    """Estimate remaining time from average seconds/step so far."""
    if step <= 0 or total_steps <= step:
        return format_elapsed(0)
    remaining = (elapsed / step) * (total_steps - step)
    return format_elapsed(remaining)


def print_table(
    title: str,
    rows: list[tuple[str, str, str]],
    log: Callable[..., None] = print,
) -> None:
    """Print a simple ASCII Setting / Value / Notes table."""
    headers = ("Setting", "Value", "Notes")
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def fmt(cols: tuple[str, str, str]) -> str:
        return (
            f"| {cols[0]:<{widths[0]}} "
            f"| {cols[1]:<{widths[1]}} "
            f"| {cols[2]:<{widths[2]}} |"
        )

    rule = (
        f"+-{'-' * widths[0]}-"
        f"+-{'-' * widths[1]}-"
        f"+-{'-' * widths[2]}-+"
    )
    log()
    log(title)
    log(rule)
    log(fmt(headers))
    log(rule)
    for row in rows:
        log(fmt(row))
    log(rule)
