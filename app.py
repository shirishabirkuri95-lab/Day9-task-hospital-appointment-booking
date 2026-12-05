import time
start_time = time.time()

appointments = []

def book_appointment():
    name = input("Patient Name: ")
    doctor = input("Doctor Name: ")
    date = input("Date (DD-MM-YYYY): ")
    time_slot = input("Time: ")
    appt = {"patient": name, "doctor": doctor, "date": date, "time": time_slot, "status": "Confirmed"}
    appointments.append(appt)
    print("Appointment Booked Successfully!")

def view_all():
    print("\n--- All Appointments ---")
    for a in appointments:
        print(a)

def filter_appointments():
    print("\nFilter by: 1. Doctor  2. Date  3. Status")
    choice = input("Enter choice: ")
    if choice == "1":
        d = input("Enter Doctor Name: ")
        result = [a for a in appointments if a["doctor"].lower() == d.lower()]
    elif choice == "2":
        d = input("Enter Date: ")
        result = [a for a in appointments if a["date"] == d]
    else:
        s = input("Enter Status: ")
        result = [a for a in appointments if a["status"].lower() == s.lower()]
    print(f"Found {len(result)} appointments")
    for r in result:
        print(r)

while True:
    print("\n1. Book  2. View All  3. Filter  4. Exit")
    ch = input("Choice: ")
    if ch == "1":
        book_appointment()
    elif ch == "2":
        view_all()
    elif ch == "3":
        filter_appointments()
    else:
        break

end_time = time.time()
print(f"\nTotal Time Taken: {end_time - start_time:.2f} seconds")
