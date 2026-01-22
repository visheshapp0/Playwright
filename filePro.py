import json

import csv

import json
import csv

def file_proc(json_file, csv_file):
    try:
        with open(json_file, 'r') as jf:
            data = json.load(jf)

        employees = data["employees"]

        with open(csv_file, 'w', newline='') as cf:
            writer = csv.writer(cf)
            writer.writerow(["Name", "Salary", "Bonus"])

            for emp in employees:
                bonus = emp["salary"] * 0.10
                writer.writerow([emp["name"], emp["salary"], bonus])

        return True

    except Exception as e:
        raise e


if __name__ == "__main__":
    file_proc("data.json", "output.csv")
    print("CSV file created successfully!")
