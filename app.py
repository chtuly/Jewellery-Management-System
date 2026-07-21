from jewellery import Jewellery
from storage import load_data, save_data


def add_item():
    data = load_data()

    item = Jewellery(
        input("Enter Item ID: "),
        input("Enter Jewellery Name: "),
        input("Enter Category (Gold/Silver/Diamond): "),
        float(input("Enter Weight (grams): ")),
        float(input("Enter Price: "))
    )

    data.append(item.to_dict())
    save_data(data)

    print("\nItem Added Successfully!\n")


def view_items():
    data = load_data()

    if not data:
        print("\nNo Jewellery Found.\n")
        return

    print("\n========= Jewellery List =========")

    for item in data:
        print("-" * 40)
        print(f"ID       : {item['ID']}")
        print(f"Name     : {item['Name']}")
        print(f"Category : {item['Category']}")
        print(f"Weight   : {item['Weight']} g")
        print(f"Price    : ₹{item['Price']}")


def search_item():
    data = load_data()

    item_id = input("Enter Item ID: ")

    for item in data:
        if item["ID"] == item_id:
            print("\nItem Found")
            print(item)
            return

    print("Item Not Found")


def delete_item():
    data = load_data()

    item_id = input("Enter Item ID: ")

    new_data = [item for item in data if item["ID"] != item_id]

    save_data(new_data)

    print("Item Deleted Successfully")


def menu():

    while True:

        print("\n==============================")
        print(" Jewellery Management System ")
        print("==============================")
        print("1. Add Jewellery")
        print("2. View Jewellery")
        print("3. Search Jewellery")
        print("4. Delete Jewellery")
        print("5. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_item()

        elif choice == "2":
            view_items()

        elif choice == "3":
            search_item()

        elif choice == "4":
            delete_item()

        elif choice == "5":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()