from datetime import datetime
import csv
import os

# task = {}
while True:
    name = input("Enter the name of your Assignment: ")

    while True:
        try:
            deadline = input("Enter deadline of your Assignment (DD-MM-YYYY): ")
            deadline_date = datetime.strptime(deadline, "%d-%m-%Y").date()
            break
        except ValueError:
            print("Invalid date format!")

    while True:
        status = input("Enter status of your Assignment (Pending/Completed): ").title()

        if status in ["Pending", "Completed"]:
            break

        print("Invalid status!")

    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(base_dir, "assignment.csv")
    file_exists = os.path.exists(csv_file)

    with open(csv_file, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Name', 'Deadline', 'Status'])

        writer.writerow([name, deadline_date, status])

    choice = input("Add another assignment? (y/n): ").lower()

    if choice != "y":
        break