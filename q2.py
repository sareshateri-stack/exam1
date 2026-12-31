try:
    
    file = open("contacts.txt", "w")
    file.write("Ali - 09123456789\n")
    file.write("Reza - 09123456780\n")
    file.write("Sara - 09123456781\n")

    file.close()

    file = open("contacts.txt", "r")

    contacts = file.readlines()

    file.close()
    
    print("Contacts List:")

    for contact in contacts:
        print(contact.strip())

    
    print("\nTotal Contacts:", len(contacts))

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("Permission denied.")

except Exception as error:
    print("An error occurred:", error)