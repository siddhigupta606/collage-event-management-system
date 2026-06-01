from modules.file_handler import load_data, save_data

REG_FILE = "data/registrations.json"


def register_student():

    registrations = load_data(REG_FILE)

    student = {
        "name": input("Student Name: "),
        "roll_no": input("Roll Number: "),
        "event_id": input("Event ID: ")
    }

    registrations.append(student)

    save_data(REG_FILE, registrations)

    print("Registration Successful")


def view_registrations():

    registrations = load_data(REG_FILE)

    if not registrations:
        print("No Registrations")
        return

    for r in registrations:
        print("\n---------------")
        print(f"Name: {r['name']}")
        print(f"Roll No: {r['roll_no']}")
        print(f"Event ID: {r['event_id']}")