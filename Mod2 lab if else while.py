#Name: Jesse Gore
#File name: jesse_state_university.py
#Description: This app accepts student names and GPA. It determines if
#a student qualifies for the Dean's List (GPA>=3.5) or the Honor Roll(GPA>=3.25)
#The program stops accepting records id the last name "ZZZ" is entered.

def check_student(first, last, gpa):
    #check GPA and print results
    if gpa >= 3.5:
        print(f"{first} {last} has made the Dean's List! (GPA: {gpa})")
    elif gpa >= 3.25:
        print(f"{first} {last} has made the Honor Roll! (GPA: {gpa})")
    else:
        print(f"{first} {last} does not qualify. (GPA: {gpa})")

def main():
    print("Welcome to Jesse State University GPA Checker \n")

    choice = input("Do you want to (1) use sample students or (2) add your own? Enter 1 or 2: ")
    students = []

    if choice == "1":
        #Predefined sample students
        students = [
            ("Emily", "Smith", 3.8),
            ("Michael", "Johnson", 2.9), 
            ("Sofia", "Garcia", 3.3), 
            ("Daniel", "Williams", 3.6),
            ("Priya", "Patel", 2.8),
            ("Jacob", "Brown", 3.4),
            ("Lin", "Nguyen", 3.9),
            ("Olivia", "Davis", 3.2),
            ("Mateo", "Hernandez", 3.25), 
            ("Gracie", "Gore", 4.0),
        ]
    else:
        #Interactive entry
        for i in range(10):
            last = input("Enter the student's last name (or 'ZZZ' to quit): ")
            if last.upper() == "ZZZ":
                break
            first = input("Enter the student's first name: ")

            try:
                gpa = float(input("Enter the student's GPA: "))
            except ValueError:
                print("Invalid GPA. Skipping this student.\n")
                continue
            students.append((first, last,gpa))
    #Process students
    print("\nResults: ")
    for first, last, gpa in students:
        check_student(first, last, gpa)

if __name__ == "__main__":
    main()