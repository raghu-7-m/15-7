# string_methods_demo.py
# Demonstration of Python String Methods

def main():
    try:
        # Read string from user
        text = input("Enter a string: ")

        if not text.strip():
            raise ValueError("Input string cannot be empty.")

        # Convert to uppercase
        print("\n1. Uppercase:")
        print(text.upper())

        # Convert to lowercase
        print("\n2. Lowercase:")
        print(text.lower())

        # Split the string
        delimiter = input("\nEnter a delimiter for splitting the string: ")

        if delimiter == "":
            print("Delimiter cannot be empty. Splitting by spaces.")
            words = text.split()
        else:
            words = text.split(delimiter)

        print("Split Result:", words)

        # Replace substring
        old = input("\nEnter the substring to replace: ")
        new = input("Enter the new substring: ")

        if old == "":
            print("Substring to replace cannot be empty.")
        else:
            replaced_text = text.replace(old, new)
            print("Updated String:", replaced_text)

        # Find substring
        search = input("\nEnter the character or substring to find: ")

        if search == "":
            print("Search string cannot be empty.")
        else:
            index = text.find(search)

            if index != -1:
                print(f"'{search}' found at index {index}")
            else:
                print(f"'{search}' not found in the string.")

    except ValueError as ve:
        print("Value Error:", ve)

    except Exception as e:
        print("An unexpected error occurred:", e)


if __name__ == "__main__":
    main()