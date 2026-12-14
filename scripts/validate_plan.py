"""Check ACE Music V1 Flash automatic plan metadata or a ComfyUI supplied plan."""

import argparse
from collections import Counter
import math
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("Install PyYAML to validate plans (python3 -m pip install PyYAML).")


FIELDS = ("bpm", "caption", "duration", "keyscale", "language", "timesignature")


def validate(text, comfy_duration=None):
    """Return effective seconds and advisory messages. Raise on parser errors."""
    text = text.strip()
    if not text:
        raise ValueError("empty input contains no plan")
    notes = []
    if comfy_duration is not None:
        if not math.isfinite(comfy_duration) or comfy_duration <= 0:
            raise ValueError("provide a positive finite ComfyUI node duration")
        # ComfyUI edits the text before parsing, including malformed duration lines.
        body = text.removeprefix("<think>").removesuffix("</think>").strip()
        line = f"duration: {comfy_duration:.15g}"
        body, count = re.subn(r"^duration:.*$", line, body, flags=re.MULTILINE)
        if not count:
            body += "\n" + line
    else:
        body = text.replace("<think>", "").replace("</think>", "").strip()

    plan = yaml.safe_load(body)
    if not isinstance(plan, dict):
        raise ValueError("expected one YAML mapping")
    keys = [key.value for key, _ in yaml.compose(body, Loader=yaml.SafeLoader).value
            if isinstance(key, yaml.ScalarNode)]
    duplicates = {key for key, count in Counter(keys).items() if count > 1}
    for key in sorted(duplicates):
        notes.append(f"duplicate {key!r} field")
    for key in plan:
        if key not in FIELDS:
            notes.append(f"unrecognized metadata field {key!r}")

    if comfy_duration is None:
        raw = plan.get("duration")
        try:
            if isinstance(raw, bool):
                raise ValueError
            seconds = float(raw)
            if not math.isfinite(seconds):
                raise ValueError
        except (ValueError, TypeError, OverflowError):
            raise ValueError("automatic planning requires a finite numeric duration") from None
        resolved = max(30, min(seconds, 600))
        if resolved != seconds:
            if "duration" in duplicates:
                raise ValueError("cannot rewrite duplicate duration fields")
            notes.append(f"automatic duration adjusted from {seconds:g} to {resolved:g} seconds")
    else:
        resolved = comfy_duration

    caption = plan.get("caption")
    if not isinstance(caption, str) or caption.strip().lower() in ("", "none", "null", "n/a"):
        notes.append("no usable plan caption, using the input caption")
    for key in ("keyscale", "language"):
        if key in plan and not isinstance(plan[key], str):
            notes.append(f"{key} is not text, quote it if intended as text")
    if "bpm" in plan:
        try:
            bpm = plan["bpm"]
            if isinstance(bpm, bool) or not 0.08 <= float(bpm) <= 300:
                raise ValueError
        except (ValueError, TypeError, OverflowError):
            notes.append("bpm is outside the request setting range 0.08–300")
    return resolved, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="UTF-8 plan file or - for stdin")
    parser.add_argument("--comfy-duration", type=float, metavar="SECONDS",
                        help="simulate ComfyUI's supplied plan with this node duration")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
        seconds, notes = validate(text, args.comfy_duration)
    except (OSError, ValueError, yaml.YAMLError, RecursionError, OverflowError) as error:
        parser.exit(1, f"Invalid plan: {error}\n")
    for note in notes:
        print(f"Warning: {note}", file=sys.stderr)
    print(f"Valid plan metadata ({seconds:g} seconds)")


if __name__ == "__main__":
    main()
