#!/usr/bin/env python3
"""tiny-fizzbuzz: print FizzBuzz up to a given limit.

Usage:
    python fizzbuzz.py [limit]
If no limit is provided, defaults to 100.
"""
import sys

def fizzbuzz(limit: int) -> None:
    for i in range(1, limit + 1):
        out = ''
        if i % 3 == 0:
            out += 'Fizz'
        if i % 5 == 0:
            out += 'Buzz'
        print(out or i)

def main() -> None:
    try:
        limit = int(sys.argv[1]) if len(sys.argv) > 1 else 100
        if limit < 1:
            raise ValueError
    except (ValueError, TypeError):
        sys.stderr.write('Error: limit must be a positive integer.\n')
        sys.exit(1)
    fizzbuzz(limit)

if __name__ == '__main__':
    main()
