"""Find ACE Music examples offline. Only an explicit ID prints lyrics."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="match all terms in family, style or caption")
    parser.add_argument("--language", help="language code or 'instrumental'")
    parser.add_argument("--show", metavar="ID", help="show one complete example")
    args = parser.parse_args()
    if args.show is None and not args.language and not any(t.strip() for t in args.terms):
        parser.error("provide a search term, --language or --show ID")

    path = Path(__file__).resolve().parents[1] / "assets" / "examples.json"
    examples = json.loads(path.read_text(encoding="utf-8"))

    if args.show is not None:
        if args.terms or args.language:
            parser.error("use --show ID alone")
        for song in examples:
            if song["id"] == args.show.zfill(3):
                print(song["caption"], song["lyrics"], sep="\n\n")
                return
        parser.error(f"unknown example ID {args.show}")

    count = 0
    for song in examples:
        if args.language and song["language"] != args.language.casefold():
            continue
        description = " ".join(song[key] for key in ("family", "style", "caption"))
        if all(term.casefold() in description.casefold() for term in args.terms):
            print("{id}  {language:12}  {family} / {style}".format(**song))
            count += 1
    if not count:
        parser.exit(1, "No matches. Try fewer terms or omit --language.\n")


if __name__ == "__main__":
    main()
