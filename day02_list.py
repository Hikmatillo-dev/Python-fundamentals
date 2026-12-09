scores = [55, 82, 91, 67, 74]

print(scores)
print(len(scores))
print(scores[0], scores[-1])


scores.append(100)
print(scores)
print(len(scores))

for score in scores:
    print("Score:", score)
