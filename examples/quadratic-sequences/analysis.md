# Example 2: a wrong answer → Quadratic sequences

**Input type:** one question the student got wrong, with their working
**Level:** GCSE (Higher)
**Output:** [teacher handout](quadratic-sequences-teacher.pdf) · [student handout](quadratic-sequences-student.pdf) · [data](questions.json)

![Input and output](preview.png)

## The input

> Find an expression for the nth term of the sequence 5, 12, 23, 38, 57, …

The student found the second difference (4) correctly, then wrote **4n²** and finished with **4n² + 1**. The correct answer is **2n² + n + 2**.

## Diagnosing the mistake

The working shows exactly where it went wrong: the n² coefficient is **half** the second difference, not the second difference itself. The student also only subtracted from the first term, so they missed that the remainder is a linear sequence (n + 2), not a constant.

So the lesson has two jobs: fix the "half" step, and practise finding the linear part that is left over.

## Step 1: core method

Half the second difference gives the n² coefficient. Subtract that n² part from every term; what is left is a linear sequence.

## Step 2: question types

| # | Question type | What is given | Key step |
|---|---|---|---|
| 1 | Find the nth term | The first few terms | Halve the second difference, then find the linear part left over |
| 2 | Is a number in the sequence? | The nth term and a number | Find whether a whole-number n gives that number exactly |
| 3 | Find the unknowns from given terms | An nth term with letters, and some terms | Substitute to get two equations and solve them together |

## Step 3: practice generated

| Type | Original from the input | New questions | What they target |
|---|---|---|---|
| 1 | The wrong-answer question | 2 | A warm-up where the leftover part is a constant (n² + 2), and a trap with a negative second difference |
| 2 | – | 2 | One number that is a term and one that falls between two terms |
| 3 | – | 2 | Forming and solving two equations |

The original question's solution ends with a check that shows why 4n² + 1 fails at n = 2, so the student sees their own mistake caught.

## Step 4: verification

Every nth term was checked by searching all expressions an² + bn + c with whole-number a, b, c in a wide range and confirming exactly one fits the given terms. "Is it a term?" answers were checked by testing every n up to 1000.
