
def check_result(name, score, attendance):
    print("\n--- STUDENT REPORT ---")
    print(f"Student Name: {name}")
    print(f"Score: {score}/100")
    print(f"Attendance: {attendance}%")

    if not (0 <= score <= 100) or not (0 <= attendance <= 100):
        print("Invalid score or attendance.")
        return

    if score >= 50 and attendance >= 75:
        result = "Passed"
    elif score >= 50 and attendance < 75:
        result = "Passed academically, but attendance is too low."
    else:
        result = "Needs improvement."

    print(f"Result: {result}")

    if score % 2 == 0:
        print("Score type: Even")
    else:
        print("Score type: Odd")

    match score // 10:
        case 10 | 9:
            grade = "A"
        case 8:
            grade = "B"
        case 7:
            grade = "C"
        case 6 | 5:
            grade = "D"
        case _:
            grade = "F"

    print(f"Grade: {grade}")
    print("----------------------")


student_name = input("Enter your name: ").strip().title()
student_score = int(input("Enter your score: "))
student_attendance = int(input("Enter your attendance: "))

check_result(student_name, student_score, student_attendance)
