# Assignment: Week 5 - SQLite GitHub Repository Tracker
# Purpose: Provide an interactive menu for managing
# and analyzing GitHub repository data.

# Import database setup and JSON import functions.
from database import createTables, importData

# Import CRUD functions.
from crud import (
    createRecord,
    readRecords,
    updateRecord,
    deleteRecord
)

# Import analytical feature functions.
from features import (
    repositoryAnalysis,
    languageAnalysis,
    contributorAnalysis
)


# Display the application menu.
def displayMenu():

    print("\n====================================")
    print("    GITHUB REPOSITORY TRACKER")
    print("    Week 5 - SQLite Integration")
    print("====================================")

    print("1. Import GitHub data")
    print("2. Create repository")
    print("3. Read repositories")
    print("4. Update repository")
    print("5. Delete repository")
    print("6. Repository Analysis")
    print("7. Language Analysis")
    print("8. Contributor Analysis")
    print("9. Exit application")


# Control the execution of the application.
def main():

    # Create the database tables if they
    # do not already exist.
    createTables()

    # Continue displaying the menu until
    # the user chooses to exit.
    while True:

        displayMenu()

        # Retrieve the user's menu selection.
        choice = input("\nEnter selection: ").strip()

        # Import GitHub JSON datasets.
        if choice == "1":
            importData()

        # Create a repository record.
        elif choice == "2":
            createRecord()

        # Display repository records.
        elif choice == "3":
            readRecords()

        # Update a repository record.
        elif choice == "4":
            updateRecord()

        # Delete a repository record.
        elif choice == "5":
            deleteRecord()

        # Display the top 10 repositories by watch count.
        elif choice == "6":
            repositoryAnalysis()

        # Display the top 10 programming languages.
        elif choice == "7":
            languageAnalysis()

        # Display the top 10 commit contributors.
        elif choice == "8":
            contributorAnalysis()
        # Exit the application.
        elif choice == "9":
            print("Exiting application.")
            break

        # Handle invalid menu selections.
        else:
            print("Invalid selection. Please try again.")


# Start the application when main.py
# is executed directly.
if __name__ == "__main__":
    main()
