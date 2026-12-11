# Example 1: a Chinese textbook page → HCF & LCM

**Input type:** a textbook page in Chinese, with the questions the student could not do highlighted
**Level:** 11+ (competition)
**Output:** [teacher handout](hcf-lcm-teacher.pdf) · [student handout](hcf-lcm-student.pdf) · [data](questions.json) · [full topic write-up](../../topics/hcf-lcm.md)

![Input and output](preview.png)

## The input

A recreated after-class exercise page, "最大公因数与最小公倍数" (HCF & LCM), with three questions. Questions 1 and 3 are highlighted: the student could not do them.

| # | Translated | Highlighted |
|---|---|---|
| 1 | Two numbers have HCF 6 and LCM 180. Find the two numbers. | ✓ |
| 2 | The difference between two numbers is 12 and their LCM is 72. Find the two numbers. | |
| 3 | Three different positive whole numbers add up to 60. What is the largest possible HCF? | ✓ |

## Step 1: core method

Write the two numbers as **d × m** and **d × n**, where d is the HCF and m, n are coprime. Then LCM = d × m × n, sum = d(m + n) and difference = d(m − n).

## Step 2: question types

| # | Question type | What is given | Key step |
|---|---|---|---|
| 1 | Find the number pairs given HCF & LCM | HCF and LCM | m × n = LCM ÷ HCF; list coprime pairs |
| 2 | Given the HCF and the sum | HCF and sum | m + n = sum ÷ HCF; list coprime pairs |
| 3 | Given the LCM and the sum or difference | LCM and sum or difference | The HCF divides both given numbers, so try each one |
| 4 | Largest possible HCF given the sum of three numbers | The sum | Make a + b + c as small as possible; d must divide the sum |

## Step 3: practice generated

| Type | Original from the input | New questions | Trap kept |
|---|---|---|---|
| 1 | Q1 | 2 (a warm-up and a trap) | A pair like (2, 6) multiplies correctly but is not coprime |
| 2 | – | 2 | Pairs that add correctly but share a factor |
| 3 | Q2 | 1 | One case (HCF = 4) gives a pair that looks right but is not coprime |
| 4 | Q3 | 1 extension | The bound 100 ÷ 3 ≈ 33 is not a divisor of 100, so the answer is 25 |

Why the student was stuck on Q1 and Q3: both need the split into d × m and d × n before anything else. The warm-ups in types 1 and 4 isolate exactly that step.

## Step 4: verification

All 9 answers were checked by a program that searched every pair (or triple) of numbers up to 1000 and listed all solutions. Each matched the written answer, including the number of solutions.
