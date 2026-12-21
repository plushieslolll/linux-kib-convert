# linux-kib-convert

Convert decimal disk capacity to binary Linux storage units.

Pass a size, input unit and optional output unit. Defaults to GiB. SI units use 1000 and IEC units use 1024.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-kib-convert.py 500 GB
```

```text
465.661287 GiB
```

## JSON Lines

Write storage conversions as newline-delimited JSON for use in scripts. The default text output stays unchanged. The converted decimal is a string to preserve precision.

```sh
python3 linux-kib-convert.py --jsonl 500 GB
```

First output record

```json
{"value": "465.6612873077392578125", "unit": "GiB"}
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Both kB and KB mean 1000 bytes. KiB continues to mean 1024 bytes.
