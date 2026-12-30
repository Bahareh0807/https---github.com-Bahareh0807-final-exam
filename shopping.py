def main():
    shopping_items = [
        "شیر",
        "برنج",
        "مرغ",
        "ماست",
        "گوجه"
    ]
    try:
        # Write shopping items to the file
        with open("shopping.txt", "w", encoding="utf-8") as file:
            file.writelines(item + "\n" for item in shopping_items)
        # Read the file
        with open("shopping.txt", "r", encoding="utf-8") as file:
            content = file.read()
        print("Shopping list:")
        print(content)
        # Check if the word exists
        if "شیر" in content:
            print("The word was found in the file.")
        else:
            print("The word was not found in the file.")
    except OSError as error:
        print("File error:", error)
if __name__ == "__main__":
    main()