
mark=int(input("Enter  marks :"))
print(f"marks={mark}")


def grade():
 if mark>=90:
    print("Grade Obtained - 'A'")
 elif mark>=75:
    print("Grade Obtained - 'B'")
 elif mark>=50:
    print("Grade Obtained - 'C'")
 else:
    print("Grade Obtained - 'F'")
grade()