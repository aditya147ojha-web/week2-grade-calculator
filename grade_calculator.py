# Student Grade Calculator
# Name: Aditya Ojha
# Week 2 Project

def calculate_grade(avg):
    if avg >= 90:
        return 'A', 'Excellent!'
    elif avg >= 80:
        return 'B', 'Very Good!'
    elif avg >= 70:
        return 'C', 'Good'
    elif avg >= 60:
        return 'D', 'Needs Improvement'
    else:
        return 'F', 'Failed'


def get_valid_number(prompt, min_val=0, max_val=100):
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Enter between {min_val}-{max_val}")
        except:
            print("Invalid input!")


def get_student_count():
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                return n
            else:
                print("Must be > 0")
        except:
            print("Invalid number!")


def collect_data():
    names = []
    marks = []
    results = []

    n = get_student_count()

    for i in range(n):
        print(f"\nStudent {i+1}")

        name = input("Name: ").strip()
        while name == "":
            name = input("Name cannot be empty: ").strip()

        m1 = get_valid_number("Math: ")
        m2 = get_valid_number("Science: ")
        m3 = get_valid_number("English: ")

        avg = (m1 + m2 + m3) / 3
        grade, comment = calculate_grade(avg)

        names.append(name)
        marks.append([m1, m2, m3])
        results.append({
            "avg": avg,
            "grade": grade,
            "comment": comment
        })

    return names, marks, results


def display_results(names, results):
    print("\n========== RESULTS ==========")
    print(f"{'Name':<15} {'Avg':<6} {'Grade':<6} Comment")
    print("-" * 50)

    for i in range(len(names)):
        print(f"{names[i]:<15} {results[i]['avg']:<6.1f} {results[i]['grade']:<6} {results[i]['comment']}")


def show_statistics(names, results):
    avgs = [r['avg'] for r in results]

    if len(avgs) == 0:
        return

    class_avg = sum(avgs) / len(avgs)
    highest = max(avgs)
    lowest = min(avgs)

    print("\n========== STATS ==========")
    print("Class Avg:", round(class_avg, 2))
    print("Highest:", highest, "-", names[avgs.index(highest)])
    print("Lowest:", lowest, "-", names[avgs.index(lowest)])


def search_student(names, results):
    key = input("Enter name to search: ").lower()

    found = False
    for i in range(len(names)):
        if key in names[i].lower():
            print(f"\nFound: {names[i]}")
            print("Average:", results[i]['avg'])
            print("Grade:", results[i]['grade'])
            print("Comment:", results[i]['comment'])
            found = True

    if not found:
        print("Student not found")


def save_to_file(names, results):
    with open("results.txt", "w") as f:
        f.write("Student Results\n\n")

        for i in range(len(names)):
            f.write(f"{names[i]} - Avg: {results[i]['avg']}, Grade: {results[i]['grade']}\n")

    print("Saved to results.txt")


def main():
    names = []
    marks = []
    results = []

    while True:
        print("\n===== MENU =====")
        print("1. Enter Data")
        print("2. Show Results")
        print("3. Show Statistics")
        print("4. Search Student")
        print("5. Save to File")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == '1':
            names, marks, results = collect_data()

        elif choice == '2':
            display_results(names, results)

        elif choice == '3':
            show_statistics(names, results)

        elif choice == '4':
            search_student(names, results)

        elif choice == '5':
            save_to_file(names, results)

        elif choice == '6':
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()