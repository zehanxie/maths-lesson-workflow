# Run it yourself

Everything used to make the examples in this repository is here: the instructions ([`skill/maths-handout-maker/SKILL.md`](../skill/maths-handout-maker/SKILL.md)) and the PDF builder ([`build_handout.py`](../skill/maths-handout-maker/scripts/build_handout.py)). There are three ways to use them.

## Option 1: as a skill in Claude (easiest)

You need a Claude account with **code execution and file creation** turned on (in Settings → Capabilities).

1. Download **`maths-handout-maker.zip`** from the [latest release](https://github.com/zehanxie/maths-lesson-workflow/releases/latest). Do not unzip it.
2. In Claude, go to **Customize → Skills** and upload the ZIP.
3. Make sure the skill is switched on.
4. Start a new chat, give it your input and ask for a handout, for example:
   - *(attach a photo of a worksheet)* "Make a handout from this page. The student got the highlighted questions wrong. Level: 11+."
   - "My student wrote 4n² + 1 for the nth term of 5, 12, 23, 38, 57. Make a GCSE handout."
   - "Make a handout on Matrices for AQA Level 2 Further Maths."
5. Claude analyses the input, verifies every answer by code and gives you a teacher PDF and a student PDF.

## Option 2: in Claude Code

Copy the `skill/maths-handout-maker` folder into your skills folder (`~/.claude/skills/`), then ask Claude Code for a handout in the same way. The PDF builder needs Playwright (see Option 3, step 1).

## Option 3: with any AI assistant, plus the PDF builder on your computer

Use this if you work with another AI assistant.

1. **Install the PDF builder** (once). You need Python 3.8 or later:
   ```
   pip install playwright
   playwright install chromium
   ```
2. **Get the questions.** Paste the contents of [`SKILL.md`](../skill/maths-handout-maker/SKILL.md) into your assistant, followed by your input. Ask it to follow Steps 1 to 4 and return the final `questions.json`.
3. **Check the answers.** If your assistant cannot run code, check each answer yourself, especially questions that ask for "all" solutions. Step 3 of the method (verify by code) is what makes the output reliable.
4. **Build the PDFs.** Save the JSON as `questions.json`, download [`build_handout.py`](../skill/maths-handout-maker/scripts/build_handout.py), and run:
   ```
   python3 build_handout.py questions.json output
   ```
   The teacher and student PDFs appear in the `output` folder.

## Tips for good results

- **Say the level.** The same topic needs different methods at 11+ and at GCSE.
- **Include the student's working** when you start from a wrong answer, so the lesson can target the exact step they got wrong.
- **Mark the questions the student could not do** when you send a whole page.
- **Ask for follow-ups:** "add 3 more to each type", "make type 2 harder", or "the student still can't do question 3".

## If something goes wrong

- **The skill doesn't seem to load in Claude**: check that code execution is on, the skill is switched on, and that you uploaded the ZIP without unzipping it.
- **"Playwright is not installed"**: run the two commands in Option 3, step 1.
- **A wrong answer or a confusing question**: please [open an issue](https://github.com/zehanxie/maths-lesson-workflow/issues) with the input and the output.
