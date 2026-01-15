score = 0
print("Welcome to Quiz")
answer1 = int(input("How many keywords are there in Python?"))
if answer1 == 33:
    print("✅Correct Answer")
    score += 1
else:
    print("❌Wrong Answer")
    score -= 1

answer2 = int(input("How many data types in Python?"))
if answer2 == 4:
    print("✅Correct Answer")
    score += 1
else:
    print("❌Wrong Answer")
    score -= 1

answer3 = str(input("How to Reverse a Word?"))
if answer3.lower() == "print(str[::-1])":
    print("✅Correct Answer")
    score += 1
else:
    print("❌Wrong Answer")
    score -= 1

answer4 = str(input("What is the answer of 25**3"))
if answer4 == 625:
    print("✅Correct Answer")
    score += 1
else:
    print("❌Wrong Answer")
    score -= 1

answer5 = str(input("What is the formula of percentage?"))
if answer5 == "sumx100/total":
    print("✅Correct Answer")
    score += 1
else:
    print("❌Wrong Answer")
    score -= 1

print("The score is ",score)
