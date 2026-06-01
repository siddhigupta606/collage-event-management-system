from modules.event_manager import add_event, view_events
from modules.registration_manager import (
    register_student,
    view_registrations
)

while True:

    print("\n===== COLLEGE EVENT MANAGEMENT =====")

    print("1. Add Event")
    print("2. View Events")
    print("3. Register Student")
    print("4. View Registrations")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_event()

    elif choice == "2":
        view_events()

    elif choice == "3":
        register_student()

    elif choice == "4":
        view_registrations()

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid Choice")