# How it works

The same five steps run on every input, whatever its format, language, level or topic. This page explains each step and why it is there.

## Accepted inputs

| Input | What the workflow does with it |
|---|---|
| A textbook or worksheet page | Transcribes every question (translating into English if needed) and builds the lesson around the ones the student could not do |
| A question a student got wrong | Uses the student's mistake to decide which step the practice must isolate |
| An exam-style question | Treats it as the core question and builds the path up to it |
| A topic name and level | Builds the question types from the syllabus for that level |

## Step 1: find the one core method

Name the topic and find the single idea that ties the input together.

> HCF & LCM: write the two numbers as d × m and d × n, where d is the HCF and m, n are coprime.
> Averages: work with totals, not means.

If the input mixes unrelated methods, the lesson says so honestly and is framed as "how to find a way in" instead of forcing one label.

## Step 2: split into question types by method

Questions are grouped by **the method that solves them, not by how they are worded**. Two questions that look different but share a key step are the same type. Each type gets a short action name, such as "Given the HCF and the sum". A lesson usually has 3 to 5 types.

The types are ordered as a gradient:

1. **Forced**: every step follows directly.
2. **Test and reject**: some cases have to be tried and crossed out.
3. **Several survive**: more than one answer works, so the student has to count, compare or maximise.

## Step 3: generate practice for each type

| Stage | Purpose |
|---|---|
| Warm-up | Isolates the key step, with small numbers |
| Bridge | Same structure, slightly less obvious |
| Core | The original question from the input |
| Extension (optional) | Adds one twist, such as an extra condition |

New questions change the numbers and context but keep **the structure and the trap** of the original (for example, a pair that is not coprime and must be crossed out, or a second solution that is easy to miss).

The test: **a student who can do the warm-ups should be able to solve the original question.**

Questions stay inside the student's toolkit for their level: an 11+ lesson uses listing cases and tables, not algebra the student has not met.

## Step 4: verify every answer by code

For every question, a short program finds **all** solutions by brute force and compares them with the written answer. This catches missed second solutions, cases that should have been rejected, and new questions that accidentally have a different number of answers. No answer is published unverified.

## Step 5: output two versions

Every solution follows one style:

- **Idea**: the key insight in one plain sentence
- **Steps**: 3 to 5 numbered steps, one move per step, with tables when cases are listed
- **Check**: substitute back; if a case was crossed out, say why it fails
- **Answer**: the final answer only

From the same data the workflow produces:

- a **teacher handout**: questions, full solutions and answers
- a **student handout**: questions and blank working space only

## The learning idea behind it

| Layer | What the student needs | Example |
|---|---|---|
| 1. Facts | Recall definitions quickly | What "coprime" means |
| 2. Procedures | Carry out a method reliably | Write the numbers as d × m and d × n |
| 3. Strategy | Decide which method fits an unfamiliar question | Spot that "sum + LCM" means "try each possible HCF" |

Most worksheets practise layer 2. Grouping by question type trains layer 3: recognising what kind of question this is.
