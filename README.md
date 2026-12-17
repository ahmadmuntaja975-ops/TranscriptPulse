# TranscriptPulse

Compute credit-weighted semester and cumulative GPAs after course retakes.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each row is a course ID, credits and grade points. The latest attempt replaces earlier attempts in cumulative totals.

## Example input

```json
{
  "semesters": [
    [
      [
        "AI",
        3,
        2
      ],
      [
        "Lab",
        1,
        4
      ]
    ],
    [
      [
        "AI",
        3,
        4
      ]
    ]
  ]
}
```

## Example result

```json
[
  {
    "gpa": 2.5,
    "cumulative": 2.5
  },
  {
    "gpa": 4.0,
    "cumulative": 4.0
  }
]
```

## Reference check

The built-in test evaluates `output[0]["gpa"] == 2.5 and output[1]["cumulative"] == 4` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
