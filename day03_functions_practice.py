def grade_from_score(score):
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"

    return grade



def average(numbers):
    if len(numbers) == 0:
        return 0
    else:
        count = len(numbers)
        average_score = sum(numbers) / count

    return average_score




assert grade_from_score(95) == "A"
assert grade_from_score(90) == "A"
assert grade_from_score(75) == "B"
assert grade_from_score(60) == "C"
assert grade_from_score(59) == "F"
assert average ([2, 4, 6]) == 4.0
assert average ([]) == 0
assert average ([50]) == 50
print("All checks passed")
