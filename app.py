from jewellery import Jewellery
from storage import load_data, save_data

def add_item():
    data = load_data()

    item = Jewellery(
        input("Item ID: "),
        input("Name: "),
        input("Category: "),
        float(input("Weight (g): ")),
        float(input("Price: "))
    )

    data.append(item.to_dict())
    save_data(data)
    print("Item added successfully!")

def view_items():
    data = load_data()

    if not data:
        print("No jewellery found.")
        return

    for item in data:
        print("-" * 40)
        for key, value in item.items():
            print(f"{key}: {value}")

def main():
    while True:
        print("\nJewellery Management")
        print("1. Add Item")
        print("2. View Items")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()