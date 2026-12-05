# IS 4487 – Business Analytics Exam Trainer (Midterm + Final)

A study app for a business analytics (pandas / data science) course. Pick **Midterm** or **Final** when it opens; the two are kept completely separate. Its **Code Lab** runs each question's pandas or scikit-learn code **one statement at a time** on real lab data and shows exactly what changed. One self-contained file; Python 3.8+ with Tkinter.

![Pick the Midterm or the Final](docs/home.png)

## Features
- **Two exams in one app:** Midterm (CRISP-DM, business understanding, EDA, data preparation, pandas) and Final (clustering, classification, regression, Naive Bayes / SVM / neural networks, text analytics and LLMs), each with its own questions, flashcards, cheat sheets and saved progress
- Practice exam, concept drills by week, code questions, business cases and case-study sets, and short written answers with model answers
- **Exam simulation** on a clock: 40 questions + 2 essays in 60 minutes (Midterm), 35 items with case-study sets and short answers in 70 minutes (Final)
- **Code Lab (F2):** steps through pandas and scikit-learn code statement by statement and shows rows, columns, dtypes, missing values, new variables, printed output and charts, with an optional *predict first* mode
- Detailed feedback on every miss: why the right answer is right, why yours isn't, what the code really outputs, and key terms to review
- Flashcards, weak-spot tracking, live cheat sheets and calculators (F3)
- Every question is tagged by source; progress is saved locally

## Screenshots
**The Final's home screen**
![Final home screen](docs/final-home.png)

**A question from the professor's practice exam**, with the code the Code Lab can step through
![Question](docs/question.png)

**A case-study question on the Final**, with the output the code really prints
![Case study](docs/case-study.png)

## How the Code Lab works
```mermaid
flowchart TD
C[Question code] --> P[Parse with ast<br/>split into statements]
D[(Embedded lab data<br/>DataFrame)] --> X
P --> X[Execute one statement<br/>sys.settrace]
X --> S[Snapshot<br/>shape, dtypes, nulls, vars]
S --> Diff[Diff vs previous step]
Diff --> UI[Data / Columns /<br/>Variables / Chart tabs]
UI -- Next step --> X
```

## Run it
```bash
python IS4487_Trainer.py
```
The quizzes need nothing else. For the Code Lab and live cheat sheets:
```bash
pip install -r requirements.txt
```
`IS4487_Midterm_Trainer.py` is the earlier midterm-only version.

## Good to know
- Only the questions tagged **PROFESSOR'S QUESTION** come from the course's practice exams and review pages. Everything else is practice material in the same style, not actual exam questions.
- No official answer keys were available, so the answers were worked out from the course material.
- The cheat sheets are for studying: the real final allows one sheet of handwritten notes only.
