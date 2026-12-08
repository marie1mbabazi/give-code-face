score1 = float(input("Score for Course 1: "))
score2 = float(input("Score for Course 2: "))
score3 = float(input("Score for Course 3: "))

if score1 < 0 or score1 > 100:
    print("Invalid score for Course 1.")
elif score2 < 0 or score2 > 100:
    print("Invalid score for Course 2.")
elif score3 < 0 or score3 > 100:
    print("Invalid score for Course 3.")

else:
    # Course 1
    if score1 >= 80:
        grade1 = "A"
    elif score1 >= 70:
        grade1 = "B"
    elif score1 >= 60:
        grade1 = "C"
    elif score1 >= 50:
        grade1 = "D"
    else:
        grade1 = "F"

    if score1 >= 50:
        result1 = "PASS"
    else:
        result1 = "FAIL"

    print("Course 1:", score1, grade1, result1)

    # Course 2
    if score2 >= 80:
        grade2 = "A"
    elif score2 >= 70:
        grade2 = "B"
    elif score2 >= 60:
        grade2 = "C"
    elif score2 >= 50:
        grade2 = "D"
    else:
        grade2 = "F"

    if score2 >= 50:
        result2 = "PASS"
    else:
        result2 = "FAIL"

    print("Course 2:", score2, grade2, result2)

    # Course 3
    if score3 >= 80:
        grade3 = "A"
    elif score3 >= 70:
        grade3 = "B"
    elif score3 >= 60:
        grade3 = "C"
    elif score3 >= 50:
        grade3 = "D"
    else:
        grade3 = "F"

    if score3 >= 50:
        result3 = "PASS"
    else:
        result3 = "FAIL"

    print("Course 3:", score3, grade3, result3)

    # Calculate average
    average = (score1 + score2 + score3) / 3

    # Overall verdict
    if score1 >= 50 and score2 >= 50 and score3 >= 50:
        if average >= 80:
            verdict = "EXCELLENT"
        else:
            verdict = "PASSED"
    elif average >= 50:
        verdict = "ALMOST"
    else:
        verdict = "NOT PASSED"

    print("Average:", average)
    print("Verdict:", verdict)