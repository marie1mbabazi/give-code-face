# Plan: Grade Checker

## Pseudocode

![Pseudocode of main.py]

### INPUT

Input scores for Course 1, Course 2 and Course 3. 

### PROCESS

# Verification of the input: any calculation is possible only if the input is valid. 
If any score is less than 0 or greater than 100, the program will display an error message “Invalid score for Course 1/ Course 2/ Course 3”. 
If the input is not a number (eg.: a word ), the program will run an error because the input asks for a float: a number, decimal or not. 

# Calculate the grade: 
If the score is: 
Higher or equal to 80, the grade is a A
Higher or equal to 70, the grade is a B
Higher or equal to 60, the grade is a C
Higher or equal to 50, the grade is a D
Below 50, the grade is an F

# Calculate the result: 
If the score is higher or equal to 50, the course has been passed. If not, the course has failed. 


1. Average: Calculate the average of the 3 scores: the sum of the three scores divided by 3. 

2. Verdict 

If the 3 scores are higher or equal to 55, then the average is considered: 
If the average is higher or equal to 80, the program will display “EXCELLENT”
If the average is below 80,  the program will display “PASS”

If not all the 3 scores are higher or equal to 55, then the average is still considered: 
If the average is higher or equal to 55,  the program will display “ALMOST” 
If the average is below 55, the program will display NOT PASSED 


### OUTPUT

Display error messages if the conditions for input are not satisfied.
Display the score, grade and result of each course.
Display the average. 
Display the verdict. 

