password = "python1234"

user_password = input("Enter Password to open diary: ")

if user_password == password:

    print("Login Sucessful")

    while True:

        print("\n--- DIGITAL DIARY---")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Diary Name")
        print("4. Total Pages")
        print("5. Purpose of Diary")
        print("6. Diary Version")
        print("7. Language")
        print("8. Storage Type")
        print("9. Security Status")
        print("10. Diary Type")
        print("11. Exit")

        choice = input("Enter Choice:").strip()

        if choice == "1":

            entry = input("Write Diary Entry:")

            file = open("diary.txt", "a")
            file.write(entry + "\n")
            file.close()

            print("Entry Saved!")

        elif choice == "2":

            try:
                file = open("diary.txt", "r")

                print("\nDiary Entries:\n")
                print(file.read())
                file.close()

            except FileNotFoundError:
                print("No diary entries found.")

        elif choice == "3":

            print("Diary Name: My Personal Digital Diary")
            input("Press Enter to continue....")

        elif choice == "4":

            print("Total Pages: 100")
            input("Press Enter to continue....")


        elif choice == "5":

            print("Purpose: Store daily thoughts and memories")
            input("Press Enter to continue....")


        elif choice == "6":

            print("Diary Version: 1.0")
            input("Press Enter to continue....")


        elif choice == "7":

            print("Language: English")
            input("Press Enter to continue....")


        elif choice == "8":

            print("Storage Type: Text file")
            input("Press Enter to continue....")


        elif choice == "9":

            print("Security Status: Protected")
            input("Press Enter to continue....")


        elif choice == "10":

            print("Diary Type: Personal Diary")
            input("Press Enter to continue....")


        elif choice == "11":
            print("Closing Diary....")
            break

        else:

            print("Invalid Choice")

else:
    print("Wrong Password")