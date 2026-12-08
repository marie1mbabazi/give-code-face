# Give Your Code a Face: Grade Checker

- **Name:** Marie Aubaine Mbabazi
- **Cohort:** [B]
- **Brief:** Grade checker. Takes scores for three courses, prints each letter grade and pass or fail, then prints the average and an overall verdict.

## Link to my live app 
https://grade-rule-checker.lovable.app

## How to run main.py

1. Make sure Python is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal in VS Code (`Ctrl + ``).
5. Run the following command:

```bash
python main.py
```

6. Enter the student's scores when prompted.
7. The program will display the grades, pass/fail results, average score, and overall verdict.

## Table test (Python test Vs Grade Checker App)

I tested my Python program and Lovable app using the same five sets of inputs.

| Test | Purpose | Scores (Course 1, 2, 3) | Python Output | App Output | Match |
|---|---|---|---|---|---|
| 1 | Normal passing scores | 85, 75, 65 | Average: 75.00; PASSED | Average: 75.00; PASSED | Yes |
| 2 | Test the maximum score (upper boundary) | 100, 100, 100 | Average: 100.00; EXCELLENT | Average: 100.00; EXCELLENT | Yes |
| 3 | Test the minimum passing score (boundary value) | 50, 50, 50 | Average: 50.00; PASSED | Average: 50.00; PASSED | Yes |
| 4 | Test failure in one course with an average above 50 | 49, 60, 70 | Average: 59.67; ALMOST | Average: 59.67; ALMOST | Yes |
| 5 | Test input validation for a score below 0 | -1, 75, 65 | Invalid score for Course 1 | Invalid score for Course 1 | Yes |

The results showed that both programs produced the same outputs for all five tests.

## Reflection

I could still recognise the grading conditions, calculations, and overall verdict in the app through the results it displayed. However, the Python code itself was no longer visible because Lovable recreated the logic in the web app.

The app gave the same results compared with Python during testing. I identified this by entering the same five sets of scores in both programs.

The AI added a more organised visual interface, including student information fields and course labels. These changes made the app easier to use.

Students and lecturers could use this app to check academic performance. Before sharing it widely, I would improve its input validation and test it with more users.



