# QuickGrade - Grade Checker

def calculate_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def main():
    print("===================================")
    print("      QuickGrade Grade Checker")
    print("===================================")

    grades = []

    while True:
        try:
            grade = float(input("Enter a grade (0-100): "))

            if 0 <= grade <= 100:
                grades.append(grade)
            else:
                print("Please enter a grade between 0 and 100.")
                continue

            another = input("Add another grade? (y/n): ").lower()

            if another != "y":
                break

        except ValueError:
            print("Invalid input. Please enter a numeric grade.")

    if len(grades) == 0:
        print("No grades entered.")
        return

    average = sum(grades) / len(grades)
    letter_grade = calculate_letter_grade(average)

    print("\n===== Grade Summary =====")
    print(f"Grades Entered: {grades}")
    print(f"Average Grade: {average:.2f}")
    print(f"Letter Grade: {letter_grade}")

    if average >= 70:
        print("Status: Passing")
    else:
        print("Status: Failing")


if __name__ == "__main__":
    main()
