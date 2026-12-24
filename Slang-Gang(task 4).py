#Task 4 - Slang-Gang
import json
import os

FILE = "slang.json"

default_slang = {
    "no cap": "No lie; being honest",
    "cap": "A lie or something fake",
    "proxy": "Marking attendance for a friend who is absent.",
    "rizz": "Charm or flirting skills",
    "backlog": "A failed subject you must clear later.",
    "slay": "To do something amazingly well",
    "sus": "Suspicious or shady",
    "delulu": "Delusional; believing something unrealistic",
    "goat": "Greatest Of All Time",
    "drip": "Stylish clothes or fashion",
    "iykyk": "If You Know, You Know",
    "cooked": "Exhausted, doomed, or in trouble",
    "cringe": "Embarrassing or awkward",
    "gyatt": "Slang expressing surprise or admiration, often about someone's body",
}


def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(slang, f, indent=4, ensure_ascii=False)


def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Could not read JSON file. Loading default dictionary.")

    return default_slang.copy()


slang = load()


def find_key(term):
    term = term.strip().lower()

    return next(
        (k for k in slang if k.lower() == term),
        None
    )


def search():
    term = input("Search term: ").strip()
    key = find_key(term)

    if key:
        print(f"{key}: {slang[key]}")
    else:
        matches = [
            k for k in slang
            if term.lower() in k.lower()
        ]

        print(
            "Not found."
            + (f" Did you mean: {', '.join(matches)}?" if matches else "")
        )


def add():
    term = input("New slang term: ").strip()

    if not term:
        print("Term can't be empty.")
        return

    if find_key(term):
        print("Already exists. Use edit to change it.")
        return

    meaning = input("Meaning: ").strip()

    if not meaning:
        print("Meaning can't be empty.")
        return

    slang[term.lower()] = meaning

    save()

    print("Added and saved successfully!")


def edit():
    key = find_key(input("Term to edit: "))

    if not key:
        print("Not found.")
        return

    meaning = input(f"New meaning for '{key}': ").strip()

    if not meaning:
        print("Meaning can't be empty.")
        return

    slang[key] = meaning

    save()

    print("Updated and saved successfully!")


def delete():
    key = find_key(input("Term to delete: "))

    if key:
        del slang[key]

        save()

        print("Deleted and saved.")
    else:
        print("Not found.")


def show_all():
    if not slang:
        print("Dictionary is empty.")
        return

    for k in sorted(slang):
        print(f"- {k}: {slang[k]}")


def main():
    actions = {
        "1": search,
        "2": add,
        "3": edit,
        "4": delete,
        "5": show_all
    }

    while True:
        print("\n--- CAMPUS SLANG DICTIONARY ---")
        print("1 Search  2 Add  3 Edit  4 Delete  5 Show all  6 Quit")

        choice = input("Choice: ").strip()

        if choice == "6":
            print("TATAAAA")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("Invalid choice.")


if not os.path.exists(FILE):
    save()

if __name__ == "__main__":
    main()
