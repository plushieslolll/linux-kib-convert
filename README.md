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

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Both kB and KB mean 1000 bytes. KiB continues to mean 1024 bytes.
