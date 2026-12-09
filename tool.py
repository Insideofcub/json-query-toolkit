"""Select a JSON value using command-line path segments."""
import json
import sys


def reject_constant(value):
    raise ValueError("invalid JSON constant: " + value)


def select(value, segments):
    for segment in segments:
        if isinstance(value, dict):
            if segment not in value:
                raise ValueError("missing object key: " + repr(segment))
            value = value[segment]
        elif isinstance(value, list):
            if not segment or any(c not in "0123456789" for c in segment):
                raise ValueError("invalid array index: " + repr(segment))
            # Avoid integer-conversion limits for arbitrarily long input.
            normalized = segment.lstrip("0") or "0"
            if len(normalized) > len(str(len(value))) or int(normalized) >= len(value):
                raise ValueError("array index out of range: " + repr(segment))
            value = value[int(normalized)]
        else:
            raise ValueError("cannot traverse a scalar at segment: " + repr(segment))
    return value


def main():
    try:
        value = json.load(sys.stdin, parse_constant=reject_constant)
        selected = select(value, sys.argv[1:])
        result = json.dumps(selected, ensure_ascii=True, allow_nan=False)
    except (ValueError, RecursionError, UnicodeError) as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
