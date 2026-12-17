"""Compute credit-weighted semester and cumulative GPAs after course retakes."""
import argparse
import json
from pathlib import Path
def average(records):
    return round(sum(c * g for c, g in records) / sum(c for c, g in records), 3)


def analyze(semesters):
    latest, report = {}, []
    for term in semesters:
        if any(c <= 0 for _, c, _ in term):
            raise ValueError("Credits must be positive")
        latest.update({name: (c, g) for name, c, g in term})
        report.append(dict(gpa=average([(c, g) for _, c, g in term]),
                           cumulative=average(latest.values())))
    return report


EXAMPLE = {'semesters': [[['AI', 3, 2], ['Lab', 1, 4]], [['AI', 3, 4]]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["gpa"] == 2.5 and output[1]["cumulative"] == 4):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
