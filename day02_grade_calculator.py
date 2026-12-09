scores = []

while True:
    user_input = input("Enter score or done: ")

    if user_input == "done":
        break

    score = int(user_input)

    if score < 0 or score > 100:
        print(f"Invalid score: {scores}", )
        continue

    scores.append(score)

if len(scores) == 0:
    print("No scores")
else:
    count = len(scores)
    average = sum(scores) / count

    print("Count:", count)
    print("Average:", average)

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    else:
        grade = "F"

    print("Grade:", grade)


