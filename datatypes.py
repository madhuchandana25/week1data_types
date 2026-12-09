# week1data_types
print("25331A05P0 ||data types output")
name = "Madhu"
age = 17
height = 5.4
grade = 'A'

print("Name:", name, type(name))
print("Age:", age, type(age))
print("Height:", height, type(height))
print("Grade:", grade, type(grade))

ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase letter")
elif ch.islower():
    print("Lowercase letter")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")
