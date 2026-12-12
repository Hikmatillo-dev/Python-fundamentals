def calculate_average(scores):
    if len(scores) == 0:
        return 0


    average = sum(scores) / len(scores)
    return average


def grade_from_average(average):
    if average >= 90:
        grade = "A"
    elif average >=75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "F"
    return grade

assert calculate_average([]) == 0
assert calculate_average([55, 82, 91]) == 76.0
assert calculate_average([100]) == 100
assert grade_from_average(76.0) == "B"
assert grade_from_average(90) == "A"
assert grade_from_average(59) == "F"


scores = []

while True:
    user_input = input("Enter score or done: ")

    if user_input == "done":
        break

    score = int(user_input)

    if score < 0 or score > 100:
        print(f"Invalid score: {score}", )
        continue


    scores.append(score)


if len(scores) == 0:
    print("No scores")
else:
    average = calculate_average(scores)

    print("Count:", len(scores))
    print("Average:", average)
    print("Grade:", grade_from_average(average))
