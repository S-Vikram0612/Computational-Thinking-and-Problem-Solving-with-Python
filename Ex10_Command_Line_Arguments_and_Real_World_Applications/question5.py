'''
5. Hospital Patient Record Management A hospital maintains patient registration and
appointment details for its outpatient department. The hospital wants to develop a Python
program to manage patient information, search for patient records and generate reports.
Consider the following patient details:
patients = { 1001: ("Arun Kumar", 35, "Cardiology", 500), 1002: ("Priya Sharma", 28,
"Neurology", 600), 1003: ("Karthik Raj", 45, "Orthopaedics", 400), 1004: ("Meena Devi",
32, "Cardiology", 500), 1005: ("Rahul Kumar", 50, "Neurology", 600) }
a) Display all patient records and display the names of patients registered under a
particular department.
b) Calculate the total consultation fees collected by the hospital and identify the patient
paying the highest consultation fee.
c) Accept a Patient ID from the user and display the corresponding patient details.
d) Allow the user to add a new patient record to the dictionary.
e) Write all patient records into patient_records.txt. Read the contents of the file and
display the records. Accept a department name and write the details of patients belonging
to that department into a separate file named department_report.txt.
'''

patients = {1001: ("Arun Kumar", 35, "Cardiology", 500), 1002: ("Priya Sharma", 28, "Neurology", 600), 1003: ("Karthik Raj", 45, "Orthopaedics", 400), 1004: ("Meena Devi", 32, "Cardiology", 500), 1005: ("Rahul Kumar", 50, "Neurology", 600)}
for pid, details in patients.items(): print(pid, details)
department = input("Department to list: ").strip().title()
for name, age, dept, fee in patients.values():
    if dept.lower() == department.lower(): print(name)
print("Total fees:", sum(p[3] for p in patients.values()))
highest = max(patients.items(), key=lambda item: item[1][3]); print("Highest fee:", highest)
pid = int(input("Patient ID: "))
print(patients.get(pid, "Patient not found"))
if input("Add a patient? (y/n): ").strip().lower() == "y":
    new_id = int(input("New patient ID: ")); name = input("Name: "); age = int(input("Age: ")); dept = input("Department: "); fee = float(input("Fee: "))
    patients[new_id] = (name, age, dept, fee)
with open("patient_records.txt", "w", encoding="utf-8") as f:
    for pid, details in patients.items(): f.write(f"{pid}: {details}\n")
with open("patient_records.txt", encoding="utf-8") as f: print(f.read())
selected = input("Department for report: ").strip().lower()
with open("department_report.txt", "w", encoding="utf-8") as f:
    for pid, details in patients.items():
        if details[2].lower() == selected: f.write(f"{pid}: {details}\n")
print("Department report written.")
