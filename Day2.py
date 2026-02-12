
name = input("Enter your name: ").title()
marks = list(map(int, input("Enter marks: ").split()))

average = sum(marks) / len(marks)

print("Student:", name)
print("Marks:", marks)
print("Average =", average)