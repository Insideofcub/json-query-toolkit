# JSON path selection CLI

Read one JSON value from standard input. Each command-line argument after the
script name is one complete path segment:

`python tool.py [SEGMENT ...]`

No segments selects the whole input. At an object, segments are exact keys:
`01` and `1` are different. At an array, a segment must contain one or more
ASCII digits and denotes a non-negative decimal index; leading zeroes are
allowed. There is no path separator or escape syntax: quote each segment as
needed by your shell. A slash, dot, empty string, or a leading dash is simply
part of a segment. For example (POSIX shell syntax):

```sh
printf '%s' '{"a/b":{"01":[4,5]}}' | python tool.py 'a/b' 01 1
printf '%s' '{"":true}' | python tool.py ''
printf '%s' '{"--help":3}' | python tool.py --help
printf '%s' '[1,2]' | python tool.py
```

On success stdout contains one JSON value followed by a newline, stderr is
empty, and the exit status is zero. Invalid JSON, a missing key, invalid or
out-of-range array index, or traversal through a scalar produces an error on
stderr and a nonzero exit status, with no JSON on stdout. Non-standard NaN and
Infinity input is rejected. Input is read as a whole; resource limits are
recommended for untrusted input.

## Verification status

Not executed. Docker was not found in the workspace environment. A reviewer
must execute both candidate and tests only in a network-disabled container
without credentials, with a read-only root filesystem, an unprivileged user,
and bounded CPU, memory, process count and execution time. Record the exact
Python version and commands and their results there. Suggested commands inside
an appropriately constrained container: `python --version` and
`python -m unittest -v test_tool`. Disable bytecode writes with
`PYTHONDONTWRITEBYTECODE=1` and mount this source read-only.
