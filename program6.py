from datetime import datetime

employees = {}

n = int(input("Enter number of employees: "))

for i in range(n):
    print(f"\nEnter details for Employee {i+1}:")
    name = input("Name: ")
    dob = input("Date of Birth (DD/MM/YYYY): ")
    desg = input("Designation: ")
    doj = input("Date of Joining (DD/MM/YYYY): ")

    employees[name] = {
        "DOB": dob,
        "Designation": desg,
        "DOJ": doj
    }

def calculate_difference(start_date, end_date):
    years = end_date.year - start_date.year
    months = end_date.month - start_date.month
    days = end_date.day - start_date.day

    if days < 0:
        months -= 1
        days += (start_date.replace(month=start_date.month % 12 + 1, day=1) - start_date.replace(day=1)).days
    if months < 0:
        years -= 1
        months += 12

    return years, months, days


employee_details = {}

today = datetime.now()

for name, details in employees.items():
    dob = datetime.strptime(details["DOB"], "%d/%m/%Y")
    doj = datetime.strptime(details["DOJ"], "%d/%m/%Y")

    age = calculate_difference(dob, today)
    exp = calculate_difference(doj, today)

    employee_details[name] = {
        "DOB": details["DOB"],
        "Designation": details["Designation"],
        "DOJ": details["DOJ"],
        "Age (Y/M/D)": f"{age[0]}/{age[1]}/{age[2]}",
        "Experience (Y/M/D)": f"{exp[0]}/{exp[1]}/{exp[2]}"
    }

print("\n=== Employee Details with Age & Experience ===")
for name, info in employee_details.items():
    print(f"\nName: {name}")
    for key, value in info.items():
        print(f"{key}: {value}")
