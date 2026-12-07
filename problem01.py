marks = {
    "Harsh": 96,
    "Ravi": 82,
    "Maya": 79,
    "Riya": 90,
}

name = input("Enter a student's name: ")

if name in marks:
    print(f"{name}'s marks: {marks[name]}")
else:
    print(f"student not found ")