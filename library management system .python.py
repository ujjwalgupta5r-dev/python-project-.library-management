import pandas as pd
import os



class Book:
    def __init__(self, book_id, name, author):
        self.book_id = book_id
        self.name = name
        self.author = author
        self.status = "Available"


class Library:
    def __init__(self):
        self.file = "library.csv"

        # Create file if not exists
        if not os.path.exists(self.file):
            df = pd.DataFrame(columns=["ID", "Name", "Author", "Status"])



    # ------------------ ADD BOOK ------------------
    def add_book(self):
        try:
            book_id = input("Enter Book ID: ")
            name = input("Enter Book Name: ")
            author = input("Enter Author: ")

            df = pd.read_csv(self.file)

            if book_id in df["ID"].astype(str).values:
                print("Book already exists!")
                return

            new_book = pd.DataFrame([[book_id, name, author, "Available"]],
                                    columns=["ID", "Name", "Author", "Status"])


            df = pd.concat([df, new_book], ignore_index=True)
            df.to_csv(self.file, index=False)

            print("Book added successfully!")

        except Exception as e:
            print("Error:", e)

    # ------------------ VIEW BOOKS ------------------
    def view_books(self):
        try:
            df = pd.read_csv(self.file)
            print("\nLibrary Books:\n", df)
        except:
            print("Error reading file")

    # ------------------ SEARCH BOOK ------------------
    def search_book(self):
        try:
            name = input("Enter book name to search: ").lower()
            df = pd.read_csv(self.file)

            result = df[df["Name"].str.lower().str.contains(name)]

            if result.empty:
                print("Book not found")
            else:
                print(result)

        except Exception as e:
            print("Error:", e)

    # ------------------ ISSUE BOOK ------------------
    def issue_book(self):
        try:
            book_id = input("Enter Book ID to issue: ")
            df = pd.read_csv(self.file)

            if book_id not in df["ID"].astype(str).values:
                print("Book not found")
                return

            index = df[df["ID"].astype(str) == book_id].index[0]

            if df.at[index, "Status"] == "Issued":
                print("Book already issued")
            else:
                df.at[index, "Status"] = "Issued"
                df.to_csv(self.file, index=False)
                print("Book issued successfully")

        except Exception as e:
            print("Error:", e)

    # ------------------ RETURN BOOK ------------------
    def return_book(self):
        try:
            book_id = input("Enter Book ID to return: ")
            df = pd.read_csv(self.file)

            index = df[df["ID"].astype(str) == book_id].index

            if len(index) == 0:
                print("Book not found")
                return

            if df.at[index[0], "Status"] == "Available":
                print("Book is already available")
            else:
                df.at[index[0], "Status"] = "Available"
                df.to_csv(self.file, index=False)
                print("Book returned successfully")

        except Exception as e:
            print("Error:", e)

    # ------------------ ANALYSIS ------------------
    def analysis(self):
        try:
            df = pd.read_csv(self.file)

            print("\nTotal Books:", len(df))
            print("Available Books:", len(df[df["Status"] == "Available"]))
            print("Issued Books:", len(df[df["Status"] == "Issued"]))

        except Exception as e:
            print("Error:", e)


# ------------------ MAIN PROGRAM ------------------

def main():
    lib = Library()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Analysis")
        print("7. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:
                lib.add_book()
            elif choice == 2:
                lib.view_books()
            elif choice == 3:
                lib.search_book()
            elif choice == 4:
                lib.issue_book()
            elif choice == 5:
                lib.return_book()
            elif choice == 6:
                lib.analysis()
            elif choice == 7:
                print("Exiting...")
                break
            else:
                print("Invalid choice")

        except ValueError:
            print("Please enter valid number")


if __name__ == "__main__":
    main()