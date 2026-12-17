"""Tails & Trails: a small registry for dogs waiting for a home."""

import csv
from pathlib import Path


DATA_FILE = Path(__file__).resolve().with_name("dogs.csv")
DOG_FIELDS = ["name", "breed", "age", "weight"]
APP_NAME = "TAILS & TRAILS RESCUE REGISTER"


def load_dogs(file_path=DATA_FILE):
    """Load dog records from a CSV file, or return an empty list if it is missing."""
    if not file_path.exists():
        return []

    dogs = []
    with file_path.open("r", newline="", encoding="utf-8") as data_file:
        reader = csv.DictReader(data_file)
        if reader.fieldnames != DOG_FIELDS:
            raise ValueError("The dogs file must have name, breed, age, and weight columns.")

        used_names = set()
        for line_number, row in enumerate(reader, start=2):
            try:
                dog = {
                    "name": row["name"].strip(),
                    "breed": row["breed"].strip(),
                    "age": int(row["age"]),
                    "weight": float(row["weight"]),
                }
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"The dogs file has invalid information on line {line_number}."
                ) from error

            if not dog["name"] or not dog["breed"] or dog["age"] < 0 or dog["weight"] <= 0:
                raise ValueError(
                    f"The dogs file has invalid information on line {line_number}."
                )
            name_key = dog["name"].casefold()
            if name_key in used_names:
                raise ValueError(
                    f"The dogs file repeats the name {dog['name']!r} on line {line_number}."
                )
            used_names.add(name_key)
            dogs.append(dog)

    return dogs


def save_dogs(dogs, file_path=DATA_FILE):
    """Write all dog records to the CSV output file."""
    with file_path.open("w", newline="", encoding="utf-8") as data_file:
        writer = csv.DictWriter(data_file, fieldnames=DOG_FIELDS)
        writer.writeheader()
        writer.writerows(dogs)


def menu():
    """Display the application menu and return the user's choice."""
    print(f"\n{APP_NAME}")
    print("1. Add a Dog")
    print("2. View Dogs")
    print("3. Find Dog")
    print("4. Delete a Dog")
    print("5. Quit")
    return input("Choose an option (1-5): ").strip()


def get_text(prompt):
    """Ask for non-empty text and return the cleaned answer."""
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print("Please enter a value.")


def get_unique_name(dogs):
    """Ask for a name not already used in the registry, ignoring letter case."""
    while True:
        name = get_text("Dog name: ")
        if all(dog["name"].casefold() != name.casefold() for dog in dogs):
            return name
        print("That name is already in the registry. Please choose another.")


def get_age():
    """Ask for a whole-number age that is zero or greater."""
    while True:
        answer = input("Dog age in years: ").strip()
        try:
            age = int(answer)
            if age >= 0:
                return age
        except ValueError:
            pass
        print("Enter a whole number that is zero or greater.")


def get_weight():
    """Ask for a dog weight that is greater than zero."""
    while True:
        answer = input("Dog weight in pounds: ").strip()
        try:
            weight = float(answer)
            if weight > 0:
                return weight
        except ValueError:
            pass
        print("Enter a number greater than zero.")


def add_dog(dogs):
    """Collect a dog's information and add the record to the list."""
    dog = {
        "name": get_unique_name(dogs),
        "breed": get_text("Dog breed: "),
        "age": get_age(),
        "weight": get_weight(),
    }
    dogs.append(dog)
    print(f"{dog['name']} was added.")


def view_dogs(dogs):
    """Print all dog records in a readable table."""
    if not dogs:
        print("There are no dogs to display.")
        return

    print(f"\n{'#':<4}{'Name':<18}{'Breed':<22}{'Age':>6}{'Weight (lb)':>15}")
    print("-" * 65)
    for number, dog in enumerate(dogs, start=1):
        print(
            f"{number:<4}{dog['name']:<18}{dog['breed']:<22}"
            f"{dog['age']:>6}{dog['weight']:>15.1f}"
        )


def find_dog(dogs):
    """Find and display a dog by name without regard to letter case."""
    search_name = input("Enter the dog's name to find: ").strip()
    for dog in dogs:
        if dog["name"].casefold() == search_name.casefold():
            print("\nDog found:")
            view_dogs([dog])
            return
    print(f"No dog named {search_name!r} was found.")


def delete_dog(dogs):
    """Delete a dog selected by its number in the displayed list."""
    if not dogs:
        print("There are no dogs to delete.")
        return False

    view_dogs(dogs)
    answer = input("Enter the number of the dog to delete (or 0 to cancel): ").strip()
    try:
        number = int(answer)
    except ValueError:
        print("Please enter a listed number.")
        return False

    if number == 0:
        print("Delete cancelled.")
        return False
    if number < 1 or number > len(dogs):
        print("Please enter a listed number.")
        return False

    removed_dog = dogs.pop(number - 1)
    print(f"{removed_dog['name']} was deleted.")
    return True


def main():
    """Load saved dogs, run the menu loop, and save changes to the CSV file."""
    try:
        dogs = load_dogs()
    except (OSError, ValueError) as error:
        print(f"Could not load dog records: {error}")
        return

    print(f"Welcome to {APP_NAME.title()}!")
    while True:
        choice = menu()
        changed = False

        if choice == "1":
            add_dog(dogs)
            changed = True
        elif choice == "2":
            view_dogs(dogs)
        elif choice == "3":
            find_dog(dogs)
        elif choice == "4":
            changed = delete_dog(dogs)
        elif choice == "5":
            print("Goodbye!")
            return
        else:
            print("Please choose a menu option from 1 to 5.")

        if changed:
            try:
                save_dogs(dogs)
                print(f"Dog records saved to {DATA_FILE.name}.")
            except OSError as error:
                print(f"Could not save dog records to {DATA_FILE}: {error}")


if __name__ == "__main__":
    main()
