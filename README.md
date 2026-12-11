# From any maths question to a full lesson

**Start from any input (a textbook page, a question a student got wrong, an exam question, or just a topic name) and get the same kind of lesson every time: the question types behind it, graded practice of the same type, and solutions with every answer checked by code.**

Students rarely get stuck because a topic is "hard". They get stuck because they cannot tell *which kind* of question they are looking at, so they do not know which method to reach for. This workflow finds the question types behind any input and builds practice that teaches a student to recognise them.

![Four different inputs, each turned into the same kind of lesson](images/workflow-overview.png)

## What goes in, what comes out

| You give it | You get back |
|---|---|
| A textbook or worksheet page (any language) | The topic and the **one core method** behind it |
| A question a student got wrong | **3 to 5 question types**, grouped by method, from easy to hard |
| An exam-style question | The original questions plus **new questions of the same type**, keeping the same trap |
| Just a topic name and level | **Worked solutions** in one consistent style, every answer **verified by code** |
| | A **teacher handout** (with solutions) and a **student handout** (with working space) |

## How it works

1. **Analyse** the input: name the topic and find the one core method that ties it together.
2. **Split into question types by method**, not by wording, and order them so each type adds one new idea.
3. **Generate practice** for each type: warm-up → bridge → the original question → extension. New questions change the numbers and context but keep the structure and the trap.
4. **Verify** every answer with a short program that finds all solutions by brute force.
5. **Output** a teacher version and a student version from the same data.

More detail: [how it works](docs/teaching-method.md) · [how questions are stored](docs/question-format.md) · [run it yourself](docs/run-it-yourself.md)

## Examples

Four inputs chosen to be as different as possible: different formats, languages, levels and topics.

| Input | Level | Topic found | Question types | See it |
|---|---|---|---|---|
| A Chinese textbook page | 11+ (competition) | HCF & LCM | 4 types, 9 questions | [walkthrough](examples/hcf-lcm/analysis.md) · [teacher](examples/hcf-lcm/hcf-lcm-teacher.pdf) · [student](examples/hcf-lcm/hcf-lcm-student.pdf) |
| A question the student got wrong | GCSE | Quadratic sequences | 3 types, 7 questions | [walkthrough](examples/quadratic-sequences/analysis.md) · [teacher](examples/quadratic-sequences/quadratic-sequences-teacher.pdf) · [student](examples/quadratic-sequences/quadratic-sequences-student.pdf) |
| Just a topic name | Further Maths | Matrices | 3 types, 7 questions | [walkthrough](examples/matrices/analysis.md) · [teacher](examples/matrices/matrices-teacher.pdf) · [student](examples/matrices/matrices-student.pdf) |
| An exam-style question | 11+ | Averages | 3 types, 7 questions | [walkthrough](examples/averages/analysis.md) · [teacher](examples/averages/averages-teacher.pdf) · [student](examples/averages/averages-student.pdf) |

Each walkthrough shows the input, the question types found, which questions are original and which are new, and how the answers were checked.

## Use it yourself

The full workflow is open: the instructions and the PDF builder that made every example here.

- **Generate your own handouts.** Upload the skill to Claude, or use the instructions with any AI assistant plus the PDF builder. Start here: [run it yourself](docs/run-it-yourself.md).
- **Print the examples.** Every example has a teacher and a student PDF, free to use in lessons.
- **Apply the method by hand.** Fill in the [lesson template](templates/topic-template.md), from your input to the question types to the practice questions.
- **Tell me how it went.** Open an issue with your input and what came out (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## About

Made by Zehan, a product manager and maths tutor in London. The method comes from years of teaching 11+, GCSE and Further Maths and building maths learning products.

The inputs in the examples were recreated for this repository: no real textbook pages or exam board questions are reproduced. All questions are original.

## Licence

Content (examples, handouts, documentation) is shared under CC BY 4.0, and the skill and PDF builder under the MIT licence. See [LICENSE.md](LICENSE.md). In short: you can use and adapt everything, including for teaching, as long as you credit this project.
