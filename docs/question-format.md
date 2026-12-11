# Question format

Every handout in this project is stored as structured data (a JSON file), not as a finished document. The same data can then be shown as a teacher version, a student version, or a web page.

See a full example: [`examples/hcf-lcm/questions.json`](../examples/hcf-lcm/questions.json).

## Structure

```
handout
├── topic        e.g. "HCF & LCM"
├── title        printed at the top, e.g. "HCF & LCM PROBLEMS"
└── sections     one per question type
    ├── subtype      the question type's name
    └── questions
        ├── difficulty   warm-up / bridge / core / trap / extension
        ├── source       new or original
        ├── question     the question text
        ├── idea         the key insight in one sentence
        ├── steps        3 to 5 steps (text, list or table)
        ├── check        substitute back
        └── answer       the final answer
```

## One question

```json
{
  "difficulty": "trap",
  "source": "new",
  "question": "Two numbers have HCF 5 and LCM 60. Find all possible pairs of numbers.",
  "idea": "Same method, but one pair is not coprime and must be crossed out.",
  "steps": [
    "Write the numbers as 5 × m and 5 × n, with m and n coprime.",
    "5 × m × n = 60, so ==m × n = 12==.",
    {
      "text": "List the pairs:",
      "table": {
        "header": ["m", "n", "coprime?"],
        "rows": [["1", "12", "✓"], ["2", "6", "✗ (both even)"], ["3", "4", "✓"]]
      }
    },
    "Multiply back by 5: ==5 and 60, 15 and 20==."
  ],
  "check": "10 and 30 would have HCF 10, not 5, so (2, 6) fails ✗.",
  "answer": "5 and 60, or 15 and 20"
}
```

## Field notes

| Field | Notes |
|---|---|
| `difficulty` | Where the question sits in its type's build-up. Not printed. |
| `source` | `new` for questions written for this project. Not printed. |
| `steps` | A step is either plain text, or an object with `text` plus a `table` or `bullets`. |
| `==...==` | Marks the result of a step; shown highlighted in the teacher version. |
| `space_mm` | Optional. Working space in the student version, in millimetres. |
| `image` | Optional. A diagram file, path relative to the JSON file. |

Maths symbols are typed as real characters (−, ×, ÷, ≤, ², √) so they display correctly everywhere.

## Why structured data

- **One source, many outputs**: teacher PDF, student PDF and web page all come from the same file.
- **Searchable**: questions can be filtered by type or difficulty.
- **Checkable**: answers can be verified by code automatically.
