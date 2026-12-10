# Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using
# multithreading.
# 1. Create a class named Patient with:
# o Patient ID
# o Patient Name
# o Disease Name
# 2. Create two threads:
#   Registration Thread
#   Consultation Thread
# 3. The Registration Thread should display patient details.
# 4. The Consultation Thread should display consultation status.
# 5. Handle the following exceptions:
#   Patient ID should be numeric.
#   Patient Name should not be empty.
#   Disease Name should not be empty.

# Q2. Hospital Patient Management System
import threading

class Patient:
    def __init__(self, pid, name, disease):
        if not pid.isdigit():
            raise Exception("Patient ID should be numeric.")
        if name.strip() == "":
            raise Exception("Patient Name should not be empty.")
        if disease.strip() == "":
            raise Exception("Disease Name should not be empty.")
        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("Registration: ID =", self.pid, ", Name =", self.name, ", Disease =", self.disease)

    def consultation(self):
        print("Consultation: Patient", self.name, "is consulted. Status: Completed")

try:
    pid = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease Name: ")

    p = Patient(pid, name, disease)

    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    t1.start()
    t1.join()
    t2.start()
    t2.join()

except Exception as e:
    print("Error:", e)