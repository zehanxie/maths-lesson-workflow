---
name: maths-handout-maker
description: Turn any maths input (a textbook or worksheet page, a photo or screenshot of problems, a question a student got wrong, an exam-style question, or just a topic name and level) into a one-lesson handout. Finds the question types behind it, writes graded same-type practice, verifies every answer by code, and builds teacher and student PDFs. For 11+ to GCSE and Further Maths.
---

# Maths handout maker

Turn one maths input into a one-lesson handout: the question types behind it, graded practice of the same type, verified worked solutions, and two A4 PDFs (teacher and student).

## Accepted inputs

- **A page of problems** (screenshot, photo or typed; any language). If some questions are marked (highlighted, circled, ticked), those are the ones the student could not do: build the lesson around them. If unsure which are marked, state your assumption.
- **A question a student got wrong**, ideally with their working. Diagnose the exact step that went wrong; the practice must isolate that step.
- **An exam-style question.** Treat it as the core question and build the path up to it.
- **A topic name and level** (e.g. "Matrices, AQA Level 2 Further Maths"). Build the question types from what the syllabus expects at that level; all questions are new.

Ask for the level (e.g. 11+, GCSE Foundation/Higher, Further Maths) if it is not clear from the input.

## Output

Always in English (questions, solutions, labels), whatever the input language:

1. In chat: the topic, its core method, and a short table of the question types (type | what is given | key step).
2. The original questions (translated if needed) plus new same-type questions, each with a worked solution and answer, graded easy → hard.
3. Two A4 PDFs: `<file_stem>-teacher.pdf` (question + solution + answer) and `<file_stem>-student.pdf` (question + blank working space). They contain only a title, numbered question-type headers and the questions: no question numbers, no source tags, no extra decoration.

## Step 1: analyse the input

- Transcribe every problem exactly. Read figures carefully (a "+" vs "×" in a denominator changes everything). If a detail is unreadable, ask rather than guess.
- Name the topic in UK English (e.g. `HCF & LCM`, `Quadratic Sequences`, `Averages`).
- Find the ONE core method that ties the input together (e.g. HCF & LCM: write the numbers as d × m and d × n with m, n coprime, so LCM ÷ HCF = m × n, sum = d(m + n), difference = d(m − n)). If the input mixes unrelated methods, say so honestly and frame the lesson as "how to find the way in" rather than forcing one label.
- For a wrong answer: name the exact mistake (e.g. "used the second difference as the n² coefficient instead of half of it").
- Group into 3–5 question types by METHOD, not wording. Name each as a short action phrase, e.g.:
  1. Find the number pairs given HCF & LCM
  2. Given the HCF and the sum
  3. Given the LCM and the sum or difference
  4. Largest possible HCF given the sum of three numbers
- The types must form a gradient: every step forced → must test cases and reject some → several answers survive, so count or maximise.
- For a hard input, or if the user asks, first explain how to solve each original in simple language and agree the teaching method before building the handout.

## Step 2: write the questions

- Each type: 1–2 warm-ups that isolate the key step, then a same-structure bridge question, then the original(s), then (if useful) one extension. Default about 3 new questions per type; more if asked. A student who can do the warm-ups must be able to solve the original.
- Later questions can say "Same method as the last question." in their idea line.
- New questions change the numbers and context but keep the structure AND the trap (e.g. a pair that is not coprime and must be crossed out, a second solution that is easy to miss, a case that breaks a size limit).
- Wording: short, plain UK exam English ("Find all possible pairs of numbers.", "The smallest possible value of … is ____.").
- Stay inside the student's toolkit for their level. For 11+ (about age 10–12): no quadratics, completing the square, Vieta, modular notation or sigma notation unless the user asks; prefer listing cases, units digits, tables and "try each value". For GCSE and above, use the methods the syllabus expects.
- Diagrams must match the original's style (e.g. a number line with only lettered points and 0, no tick numbers, if the original had none). Draw them with matplotlib as PNG and attach via `image`.
- If an original's printed answer looks wrong, keep your verified answer and flag it to the user.

### Solution style (match exactly)

- **idea**: one sentence, the key insight in plain words ("Split out the HCF, then the LCM tells you m × n.").
- **steps**: 3–5 numbered steps, one move per step (one column, one condition, one test). Wrap each step's result in `==…==` (shown green and bold): `so ==m × n = 6==`. Mark tests ✓ / ✗. Use a small table step to list cases.
- **check**: substitute back ("Check: 18 + 24 = 42 ✓. HCF is 6 ✓. LCM is 72 ✓."). When a case was crossed out, say why it fails.
- **answer**: the final answer only; add the numbers when it helps, e.g. "28 (the numbers are 20 and 8)".

## Step 3: verify by code (mandatory)

For every question, write a short Python brute force that independently finds the FULL answer set (all solutions, the count, or the max/min) and compare it with `answer`. Also confirm that new questions have the intended number of solutions. Fix and re-check before building. Never ship an unverified answer.

## Step 4: write questions.json

```json
{
  "topic": "HCF & LCM",
  "title": "HCF & LCM PROBLEMS",
  "file_stem": "hcf-lcm",
  "sections": [
    {"subtype": "Find the number pairs given HCF & LCM",
     "questions": [
       {"difficulty": "warm-up", "source": "new",
        "question": "Two numbers have HCF 4 and LCM 24. Find all possible pairs of numbers.",
        "idea": "Split out the HCF, then the LCM tells you m × n.",
        "steps": [
          "Write the numbers as 4 × m and 4 × n, where m and n are coprime.",
          "The LCM is 4 × m × n = 24, so ==m × n = 6==.",
          {"text": "List the pairs:", "table": {"header": ["m", "n", "coprime?"], "rows": [["1", "6", "✓"], ["2", "3", "✓"]]}},
          {"text": "Multiply back by 4:", "bullets": ["(1, 6) gives 4 and 24", "(2, 3) gives 8 and 12"]}
        ],
        "check": "HCF of 8 and 12 is 4, LCM is 24 ✓.",
        "answer": "4 and 24, or 8 and 12"}
     ]}
  ]
}
```

Optional per question: `space_mm` (student working space in mm), `image` (PNG path relative to the JSON). `difficulty` (warm-up / bridge / core / trap / extension) and `source` (original / new) are for the chat summary only and are not printed. For a follow-up batch use a new `file_stem` (e.g. `hcf-lcm-2`).

Maths typesetting: type real Unicode characters directly (−, ×, ÷, ≤, ≥, ², ³, √, π, ⋯, |x − 3|). Never use escapes like `−`. Use HTML where layout matters:

- Fraction: `<span class="frac"><span>3</span><span>4</span></span>`; mixed number: `2<span class="frac"><span>5</span><span>6</span></span>`
- Powers and subscripts: `<sup>`, `<sub>`
- Matrix (any size; `--c` is the number of columns, cells in row order): `<span class="mat" style="--c:2"><span>2</span><span>1</span><span>3</span><span>4</span></span>`

## Step 5: build the PDFs

Run the bundled script (it renders HTML in Chromium so maths symbols and non-Latin text print correctly):

```
python3 <this skill's folder>/scripts/build_handout.py questions.json <output folder>
```

It needs Playwright with Chromium. If the import fails, run `pip install playwright` and `playwright install chromium` first.

## Step 6: check visually, then deliver

- Render every page of both PDFs to PNG (e.g. `pdftoppm -r 70 -png`) and look: symbols correct (minus signs, fractions, powers, matrices), no cut-off boxes, diagrams match the original style, the student version has no answers, headers numbered 1, 2, 3…, no question numbers.
- Give the user both PDFs.
- Chat reply, short, in the user's language: topic + core method in one line; the question-type table; for each type, which questions are originals and which are new; for a wrong answer or marked questions, how they are solved in 2–3 lines; any suspected textbook errors. Say that all answers were checked by code.

## Follow-ups

- "Add N more to each type" / "make it harder" → add to the JSON, keep the gradient, re-verify, rebuild with a new `file_stem`.
- "The student still can't do Qx" → find the gap (which step they cannot do alone), add a targeted warm-up before it and say where it goes.
- "Does this cover the original?" → give an honest coverage check per original question and list missing skills.
