scores = {"Ali": 92, "Vali": 67, "Dilnoza": 88, "Nodira": 59}

if len(scores) == 0:
    print("No students")
else:
    passed = 0
    best_name = ""
    best_score = -1

    for name, scored in scores.items():
        print(name, "scored", scored)

        if scored >= 60:
            passed += 1

        if scored  > best_score:
            best_score = scored
            best_name = name

    print("Students:", len(scores))
    print("Passed:", passed)
    print("Best:", best_name, best_score)
