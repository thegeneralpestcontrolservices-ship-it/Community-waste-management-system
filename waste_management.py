
waste_records = []

def add_record():
    location = input("Enter community: ")
    waste_type = input("Enter waste type: ")
    quantity = input("Enter quantity in bags: ")

    record = {
        "location": location,
        "waste_type": waste_type,
        "quantity": quantity
    }

    waste_records.append(record)
    print("Record added successfully!")


def view_records():
    if not waste_records:
        print("No records available.")
        return

    for record in waste_records:
        print("\nCommunity:", record["location"])
        print("Waste type:", record["waste_type"])
        print("Quantity:", record["quantity"])


def main():
    while True:
        print("\nCOMMUNITY WASTE MANAGEMENT SYSTEM")
        print("1. Add waste record")
        print("2. View waste records")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
