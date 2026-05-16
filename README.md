# tiny-fizzbuzz

A tiny, zero‑dependency Python script that prints the FizzBuzz sequence.

## Usage
```bash
python fizzbuzz.py <limit>
```
- `<limit>`: Positive integer indicating how many numbers to evaluate (default: 100).

## Example
```bash
$ python fizzbuzz.py 15
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## How it works
The script iterates from 1 to the given limit and prints:
- "Fizz" for numbers divisible by 3,
- "Buzz" for numbers divisible by 5,
- "FizzBuzz" for numbers divisible by both 3 and 5,
- the number itself otherwise.

No external libraries are required; it runs on any Python 3 interpreter.