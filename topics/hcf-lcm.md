# HCF & LCM

**Level:** 11+ and GCSE
**Handout:** [teacher version](../examples/hcf-lcm/hcf-lcm-teacher.pdf) · [student version](../examples/hcf-lcm/hcf-lcm-student.pdf)

## Core method

Write the two numbers as **d × m** and **d × n**, where **d is the HCF** and **m and n are coprime** (they share no factor other than 1). Then:

| Quantity | In terms of d, m, n |
|---|---|
| LCM | d × m × n |
| LCM ÷ HCF | m × n |
| Sum | d × (m + n) |
| Difference | d × (m − n) |

Almost every HCF & LCM word problem turns into "find m and n", then multiply back by d.

## Question types

| # | Question type | What is given | Key step |
|---|---|---|---|
| 1 | Find the number pairs given HCF & LCM | HCF and LCM | m × n = LCM ÷ HCF; list coprime pairs |
| 2 | Given the HCF and the sum | HCF and sum | m + n = sum ÷ HCF; list coprime pairs |
| 3 | Given the LCM and the sum or difference | LCM and sum (or difference) | The HCF divides both numbers given, so try each possible HCF |
| 4 | Largest possible HCF given the sum of three numbers | Sum of three numbers | Make a + b + c as small as possible; d must divide the sum |

The types get harder in order: in type 1 every step is forced; in type 3 several cases must be tried and rejected; in type 4 the student must find a maximum.

## Common mistakes

- **Forgetting "coprime"**: in type 1, (2, 6) multiplies to 12 but is not coprime, so it gives the wrong HCF.
- **Stopping at one answer**: "Find all possible pairs" usually has more than one.
- **Assuming the HCF is 1**: in type 3, the HCF is unknown and must be found by trying cases.
- **Ignoring divisibility**: in type 4, 100 ÷ 3 ≈ 33, but the HCF must divide 100 exactly, so it is 25.

---

## Examples

### 1. Find the number pairs given HCF & LCM

**Two numbers have HCF 5 and LCM 60. Find all possible pairs of numbers.**

<details>
<summary>Solution</summary>

**Idea:** Split out the HCF, then the LCM tells you m × n. One pair will not be coprime.

1. Write the numbers as 5 × m and 5 × n, with m and n coprime.
2. 5 × m × n = 60, so **m × n = 12**.
3. List the pairs:

   | m | n | coprime? |
   |---|---|---|
   | 1 | 12 | ✓ |
   | 2 | 6 | ✗ (both even) |
   | 3 | 4 | ✓ |

4. Multiply back by 5.

**Check:** 10 and 30 would have HCF 10, not 5, so (2, 6) fails.

**Answer:** 5 and 60, or 15 and 20

</details>

### 2. Given the HCF and the sum

**Two numbers have HCF 6 and their sum is 48. Find all possible pairs of numbers.**

<details>
<summary>Solution</summary>

**Idea:** The sum is 6 × (m + n), so find m + n first.

1. 6 × (m + n) = 48, so **m + n = 8**.
2. Pairs that add to 8: (1, 7) ✓, (2, 6) ✗, (3, 5) ✓, (4, 4) ✗.
3. Multiply back by 6.

**Check:** 18 + 30 = 48, and the HCF of 18 and 30 is 6.

**Answer:** 6 and 42, or 18 and 30

</details>

### 3. Given the LCM and the sum or difference

**The difference between two numbers is 12 and their LCM is 72. Find the two numbers.**

<details>
<summary>Solution</summary>

**Idea:** Try each possible HCF; one case looks right but is not coprime.

1. The HCF divides both 12 and 72, so it is 1, 2, 3, 4, 6 or 12.
2. For each HCF, find m − n and m × n:

   | HCF | m − n | m × n | pair? |
   |---|---|---|---|
   | 1 | 12 | 72 | ✗ |
   | 2 | 6 | 36 | ✗ |
   | 3 | 4 | 24 | ✗ |
   | 4 | 3 | 18 | 6 and 3, not coprime ✗ |
   | 6 | 2 | 12 | ✗ |
   | 12 | 1 | 6 | 3 and 2 ✓ |

3. So the HCF is 12, m = 3, n = 2. Multiply back by 12.

**Check:** 36 − 24 = 12, and the LCM of 24 and 36 is 72.

**Answer:** 24 and 36

</details>

### 4. Largest possible HCF given the sum of three numbers

**Three positive whole numbers (not necessarily different) add up to 100. What is the largest possible HCF of the three numbers?**

<details>
<summary>Solution</summary>

**Idea:** Write the numbers as d × a, d × b, d × c and make a + b + c as small as possible. d must also divide 100.

1. 100 = d × (a + b + c), and the smallest a + b + c is 1 + 1 + 1 = 3.
2. So d ≤ 100 ÷ 3 ≈ 33. But d must divide 100: 33 ✗, 25 ✓.
3. d = 25 gives a + b + c = 4, for example 1 + 1 + 2.

**Check:** 25 + 25 + 50 = 100, and the HCF is 25.

**Answer:** 25 (the numbers are 25, 25 and 50)

</details>

---

The full handout has 9 questions across the four types, each answer checked by code.
