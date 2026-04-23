q1 = float(input("Enter 1st qaurter grade: "))
q2_t = float(input("Enter 2nd qaurter tentative grade: "))
q3_t = float(input("Enter 3rd qaurter tentative grade: "))
q4_t = float(input("Enter 4th qaurter tentative grade: "))

q2 = q1 + 2 * (q2_t) / 3
q3 = q2 + 2 * (q3_t) / 3
q4 = q3 + 2 * (q4_t) / 3

avg = (q1 + q2 + q3 + q4) / 4
print("Final grade:", round(avg, 2))

if avg >= range(96, 100):
    print("Excellent")
elif avg >= range(84, 95.99):
    print("Very Good")
elif avg >= range(72, 83.99):
    print("Good")
elif avg >= range(60, 71.99):
    print("Satisfactory")
elif avg >= range(50, 59.99):
    print("Fair")
elif avg >= range(40, 49.99):
    print("Failed on Condition")
else:
    print("Failed")

    