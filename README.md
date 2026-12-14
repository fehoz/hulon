# hulon

Need null census for CSV files without pulling in a framework? hulon does that one job in plain Python.

hulon: compact csv utility for null census (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/hulon/releases)
- [Wiki](https://github.com/fehoz/hulon/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/hulon
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m hulon input.csv
```

Or from code:

```python
from main import run

status = run(["--strict", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |

## Why

The tool exists because header names often differ only in case, spaces or punctuation. A related trap is that empty trailing columns change the field count per row.

## Edge cases it handles

- Numeric-looking IDs lose leading zeros when opened in spreadsheets.
- RFC 4180 is followed loosely; quoted newlines inside fields are common.
- Excel adds a BOM and may use semicolons in some locales.

## FAQ

**What about very large inputs?**
It streams rows where the format allows, so memory stays roughly flat.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Does it change my CSV files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Contributing

Small pull requests with a test case are welcome.

## Background

Header names often differ only in case, spaces or punctuation. Empty trailing columns change the field count per row. Numeric-looking IDs lose leading zeros when opened in spreadsheets. RFC 4180 is followed loosely; quoted newlines inside fields are common. Excel adds a BOM and may use semicolons in some locales. Mixed line endings appear when files are concatenated.

## Example report

```
hulon: row 1: fix - header names often differ only in case, spaces or punctuatio
hulon: row 2: ok - empty trailing columns change the field count per row
hulon: row 3: ok - numeric-looking IDs lose leading zeros when opened in spread
hulon: row 4: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
hulon: row 5: warn - Excel adds a BOM and may use semicolons in some locales
hulon: row 6: fix - mixed line endings appear when files are concatenated
hulon: row 7: warn - header names often differ only in case, spaces or punctuatio
hulon: row 8: warn - empty trailing columns change the field count per row
hulon: row 9: fix - numeric-looking IDs lose leading zeros when opened in spread
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. Errors go to stderr and findings to stdout. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
