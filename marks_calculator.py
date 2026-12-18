
name = input("Enter student name: ")

m1 = int(input("Enter Subject 1 marks: "))
m2 = int(input("Enter Subject 2 marks: "))
m3 = int(input("Enter Subject 3 marks: "))
m4 = int(input("Enter Subject 4 marks: "))
m5 = int(input("Enter Subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("\n----- Student Result -----")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

if all(0 <= m <= 100 for m in [m1, m2, m3, m4, m5]):
    if all(m >= 35 for m in [m1, m2, m3, m4, m5]):
        print("Result: PASS")
    else:
        print("Result: FAIL")
else:
    print("Invalid marks! Enter marks between 0 and 100.")
print("Thank you for using Student Marks Calculator!")