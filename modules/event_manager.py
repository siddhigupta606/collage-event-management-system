from modules.file_handler import load_data, save_data

EVENT_FILE = "data/events.json"


def add_event():
    events = load_data(EVENT_FILE)

    event = {
        "id": len(events) + 1,
        "name": input("Event Name: "),
        "date": input("Date: "),
        "venue": input("Venue: ")
    }

    events.append(event)

    save_data(EVENT_FILE, events)

    print("Event Added Successfully")


def view_events():
    events = load_data(EVENT_FILE)

    if not events:
        print("No Events Found")
        return

    for event in events:
        print("\n----------------")
        print(f"ID: {event['id']}")
        print(f"Name: {event['name']}")
        print(f"Date: {event['date']}")
        print(f"Venue: {event['venue']}")