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

patients = {
    1001: ("Arun Kumar", 35, "Cardiology", 500),
    1002: ("Priya Sharma", 28, "Neurology", 600),
    1003: ("Karthik Raj", 45, "Orthopaedics", 400),
    1004: ("Meena Devi", 32, "Cardiology", 500),
    1005: ("Rahul Kumar", 50, "Neurology", 600)
}
print("All patient records:")
for patient_id in patients:
    print(patient_id, patients[patient_id])
department = input("Enter department to list: ").strip().title()
print("Patients in", department, ":")
for patient_id in patients:
    patient = patients[patient_id]
    if patient[2].lower() == department.lower():
            print(patient[0])
total_fees = 0
highest_fee = -1
highest_patients = []
for patient_id in patients:
    patient = patients[patient_id]
    fee = patient[3]
    total_fees = total_fees + fee
    if fee > highest_fee:
            highest_fee = fee
            highest_patients = [patient[0]]
    elif fee == highest_fee:
            highest_patients.append(patient[0])
print("Total consultation fees:", total_fees)
print("Highest consultation fee:", highest_fee, highest_patients)
search_id = int(input("Enter Patient ID to search: "))
if search_id in patients:
    print("Patient details:", patients[search_id])
else:
    print("Patient not found")
new_id = int(input("New patient ID: "))
new_name = input("New patient name: ")
new_age = int(input("New patient age: "))
new_department = input("New patient department: ").strip().title()
new_fee = float(input("Consultation fee: "))
patients[new_id] = (new_name, new_age, new_department, new_fee)
fh = open("patient_records.txt", "w")
for patient_id in patients:
    fh.write(str(patient_id) + ", " + str(patients[patient_id]) + "\n")
fh.close()
fh = open("patient_records.txt", "r")
print(fh.read())
fh.close()
report_department = input("Department for report: ").strip().title()
fh = open("department_report.txt", "w")
for patient_id in patients:
    patient = patients[patient_id]
    if patient[2].lower() == report_department.lower():
            fh.write(str(patient_id) + ", " + str(patient) + "\n")
fh.close()
print("Department report written to department_report.txt")
