import csv
import os

FILE_NAME = "students.csv"

def grade_and_gpa(avg):
    if avg >= 90:
        return "A+", 9.0
    elif avg >= 80:
        return "A", 8.0
    elif avg >= 70:
        return "B", 7.0
    elif avg >= 60:
        return "C", 6.0
    elif avg >= 50:
        return "D", 5.0
    else:
        return "F", 4.0

def load_records():
    records = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
    return records

def save_records(records):
    with open(FILE_NAME, "w", newline='') as file:
        fieldnames = ["Name", "Roll", "Sub1", "Sub2", "Sub3", "Sub4", "Sub5", "Total", "Average", "Grade", "GPA"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll Number: ")
    marks = []
    for i in range(5):
        m = float(input(f"Enter marks for Subject {i+1}: "))
        marks.append(m)
    total = sum(marks)
    avg = total / 5
    grade, gpa = grade_and_gpa(avg)
    record = {
        "Roll": roll, "Name": name,
        "Sub1": marks[0], "Sub2": marks[1], "Sub3": marks[2], "Sub4": marks[3], "Sub5": marks[4],
        "Total": total, "Average": avg, "Grade": grade, "GPA": gpa
    }
    records = load_records()
    records.append(record)
    save_records(records)
    print("Student record added successfully.\n")

def search_student():
    roll = input("Enter Roll Number to Search: ")
    records = load_records()
    for r in records:
        if r["Roll"] == roll:
            print(f"\n--- Student Found ---")
            for k, v in r.items():
                print(f"{k}: {v}")
            return
    print("Student not found.\n")

def delete_student():
    roll = input("Enter Roll Number to Delete: ")
    records = load_records()
    new_records = [r for r in records if r["Roll"] != roll]
    if len(new_records) == len(records):
        print("❌ Student not found.")
    else:
        save_records(new_records)
        print("Record deleted successfully.\n")

def modify_student():
    roll = input("Enter Roll Number to Modify: ")
    records = load_records()
    for r in records:
        if r["Roll"] == roll:
            print("Enter new details (leave blank to keep old value):")
            name = input(f"Name ({r['Name']}): ") or r["Name"]
            marks = []
            for i in range(1, 6):
                m = input(f"Marks for Subject {i} ({r[f'Sub{i}']}): ")
                marks.append(float(m) if m else float(r[f"Sub{i}"]))
            total = sum(marks)
            avg = total / 5
            grade, gpa = grade_and_gpa(avg)
            r.update({
                "Name": name, "Sub1": marks[0], "Sub2": marks[1],
                "Sub3": marks[2], "Sub4": marks[3], "Sub5": marks[4],
                "Total": total, "Average": avg, "Grade": grade, "GPA": gpa
            })
            save_records(records)
            print("Record modified successfully.\n")
            return
    print("Student not found.\n")

def show_sorted_records():
    records = load_records()
    if not records:
        print("No records found.\n")
        return
    sorted_records = sorted(records, key=lambda r: float(r["Total"]), reverse=True)
    print("\n--- Students Sorted by Total Marks ---")
    for r in sorted_records:
        print(f"{r['Roll']} - {r['Name']} : {r['Total']}")
    print()

def highest_and_lowest():
    records = load_records()
    if not records:
        print("No records available.\n")
        return
    highest = max(records, key=lambda r: float(r["Total"]))
    lowest = min(records, key=lambda r: float(r["Total"]))
    print("\n Highest Scorer:")
    print(f"{highest['Name']} ({highest['Roll']}) - {highest['Total']}")
    print("\n Lowest Scorer:")
    print(f"{lowest['Name']} ({lowest['Roll']}) - {lowest['Total']}\n")

def display_all():
    records = load_records()
    if not records:
        print("No records found.\n")
        return
    print("\n--- All Student Records ---")
    for r in records:
        print(f"{r['Roll']} - {r['Name']} | Total: {r['Total']} | Avg: {r['Average']} | Grade: {r['Grade']} | GPA: {r['GPA']}")
    print()


def main():
    while True:
        print("""
1. Add Student
2. Search Student
3. Modify Student
4. Delete Student
5. Display All Students
6. Sort by Marks
7. Highest and Lowest Marks
8. Exit
""")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            modify_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_all()
        elif choice == "6":
            show_sorted_records()
        elif choice == "7":
            highest_and_lowest()
        elif choice == "8":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()

