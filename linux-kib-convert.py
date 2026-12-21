#!/usr/bin/env python3
"""Convert decimal disk capacity to binary Linux storage units"""
import json
import argparse
from decimal import Decimal, InvalidOperation


def parse_size(text):
    try:
        return Decimal(text)
    except InvalidOperation:
        raise argparse.ArgumentTypeError('Expected a decimal size') from None


units = {'B': 1, 'kB': 1000}
for i,letter in enumerate('KMGTPE',1):
    units[letter+'B'] = 1000**i
    units[letter+'iB'] = 1024**i
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('value',type=parse_size)
p.add_argument('unit',choices=units)
p.add_argument('target',choices=units,nargs='?',default='GiB')
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
a = p.parse_args()
if not a.value.is_finite() or a.value<0:
    p.error('Use a finite nonnegative size')
converted = a.value * units[a.unit] / units[a.target]
if a.jsonl:
    print(json.dumps({
        'value': str(converted),
        'unit': a.target,
    }, allow_nan=False))
else:
    print(f'{converted:.6f} {a.target}')
