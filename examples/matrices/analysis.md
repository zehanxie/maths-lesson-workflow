# Example 3: just a topic name → Matrices

**Input type:** a topic name and level only, with no questions
**Level:** AQA Level 2 Further Maths
**Output:** [teacher handout](matrices-teacher.pdf) · [student handout](matrices-student.pdf) · [data](questions.json)

![Input and output](preview.png)

## The input

> **Topic:** Matrices
> **Level:** AQA Level 2 Further Maths

With no questions to start from, the question types are built from what the syllabus expects at this level: multiplying 2 × 2 matrices, solving for unknown entries, and linking matrices to transformations.

## Step 1: core method

Multiply a row of the first matrix by a column of the second. For transformations, **the columns of the matrix are where (1, 0) and (0, 1) end up.**

## Step 2: question types

| # | Question type | What is given | Key step |
|---|---|---|---|
| 1 | Multiply matrices | Two matrices | Row of the first × column of the second, one entry at a time |
| 2 | Find unknowns in a matrix | A product with letters in it | Multiply out with letters and match each entry |
| 3 | Matrices and transformations | A matrix, or a transformation | Read the columns as the images of (1, 0) and (0, 1) |

## Step 3: practice generated

All 7 questions are new, since the input had none.

| Type | Questions | Trap built in |
|---|---|---|
| 1 | 2 | Order matters: row of the first, column of the second |
| 2 | 2 | In $M^2$, one entry gives $x = \pm 3$ and another rules out $-3$ |
| 3 | 3 | "A followed by B" is $BA$, not $AB$, and the two give different reflections |

For example, the last question combines a reflection in the x-axis, $A = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$, with a rotation of 90° anticlockwise, $B = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$. The correct single matrix is $BA = \begin{pmatrix}0&1\\1&0\end{pmatrix}$, a reflection in $y = x$. Multiplying in the wrong order gives a reflection in $y = -x$.

## Step 4: verification

Every product was computed by code. Unknowns were found by searching all whole-number values in a range and confirming exactly one fits. Each transformation was checked by applying the matrix to (1, 0), (0, 1) and a test point such as (2, 5).
