# Example 4: an exam-style question → Averages

**Input type:** one exam-style question in English
**Level:** 11+
**Output:** [teacher handout](averages-teacher.pdf) · [student handout](averages-student.pdf) · [data](questions.json)

![Input and output](preview.png)

## The input

> The mean of 5 numbers is 12. One number is removed. The mean of the remaining 4 numbers is 11. What number was removed? *(2 marks)*

## Step 1: core method

**Work with totals, not means.** Total = mean × how many. Almost every averages problem at this level becomes "compare two totals".

## Step 2: question types

One input question points to a wider family of problems that use the same idea:

| # | Question type | What is given | Key step |
|---|---|---|---|
| 1 | A value is added or removed | Mean before and after | Compare the total before and the total after |
| 2 | Find the value needed for a target mean | Some values and a target mean | Total needed minus total so far |
| 3 | Combine two groups | Two groups with their sizes and means | Add the totals, not the means |

## Step 3: practice generated

| Type | Original from the input | New questions | Trap built in |
|---|---|---|---|
| 1 | The input question | 2 | When the teacher joins, the group has 7 people, not 6 |
| 2 | – | 2 | The score needed (110) is more than the maximum possible (100) |
| 3 | – | 2 | Averaging the two means gives 65, but the correct mean is 66 |

## Step 4: verification

Every answer was checked by code: missing values by searching all whole numbers from 0 to 200, and combined means by direct calculation.
