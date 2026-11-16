"""
SDC435L - Advanced Databases
Week 1 - Redis Integration

main.py

Main application for GitHub Archive data analysis
using Redis as a NoSQL database.
"""

from database import (
    connect_redis,
    import_json_file,
    count_events
)

from crud import (
    create_event,
    read_event,
    update_event,
    delete_event
)

from features import (
    analyze_event_types,
    analyze_active_users,
    analyze_active_repositories
)


def display_menu():
    """Display the application's main menu."""

    print("\n" + "=" * 60)
    print("       GITHUB ARCHIVE DATA ANALYSIS APPLICATION")
    print("                 REDIS INTEGRATION")
    print("=" * 60)

    print("\nDATABASE OPERATIONS")
    print("-" * 60)
    print("1. Import GitHub Archive JSON Data")
    print("2. Create GitHub Event")
    print("3. View GitHub Event")
    print("4. Update GitHub Event")
    print("5. Delete GitHub Event")

    print("\nDATA ANALYSIS FEATURES")
    print("-" * 60)
    print("6. Analyze GitHub Event Types")
    print("7. View Most Active GitHub Users")
    print("8. View Most Active GitHub Repositories")

    print("\nDATABASE INFORMATION")
    print("-" * 60)
    print("9. Display Total Stored Events")
    print("0. Exit Application")

    print("=" * 60)


def import_data(connection):
    """Import GitHub Archive JSON data into Redis."""

    print("\n========== IMPORT GITHUB ARCHIVE DATA ==========")

    print("\nEnter the path to your GitHub Archive JSON file.")
    print("Example: GitHubArchive-Dataset.json")

    file_path = input("\nFile path: ").strip().strip('"')

    if not file_path:
        print("\nNo file path entered.")
        return

    print("\nImporting GitHub Archive data...")

    imported_count = import_json_file(connection, file_path)

    print(f"\nImport process completed.")
    print(f"Events processed: {imported_count}")


def display_total_events(connection):
    """Display the total number of GitHub events."""

    print("\n========== DATABASE INFORMATION ==========")

    total_events = count_events(connection)

    print(f"\nTotal GitHub Events Stored: {total_events}")


def main():
    """Run the GitHub Archive application."""

    print("\nStarting GitHub Archive Data Analysis Application...")

    connection = connect_redis()

    if connection is None:
        print("\nERROR: Unable to connect to Redis.")
        print("Make sure Docker Desktop is running.")
        print("Make sure your Redis container is running.")
        return

    print("\nRedis database connection established!")

    while True:

        display_menu()

        choice = input("\nSelect an option (0-9): ").strip()

        try:

            if choice == "1":
                import_data(connection)

            elif choice == "2":
                create_event(connection)

            elif choice == "3":
                read_event(connection)

            elif choice == "4":
                update_event(connection)

            elif choice == "5":
                delete_event(connection)

            elif choice == "6":
                analyze_event_types(connection)

            elif choice == "7":
                analyze_active_users(connection)

            elif choice == "8":
                analyze_active_repositories(connection)

            elif choice == "9":
                display_total_events(connection)

            elif choice == "0":
                print("\nThank you for using GitHub Archive Data Analysis!")
                print("Application closed successfully.")
                break

            else:
                print("\nInvalid selection. Please choose 0-9.")

        except KeyboardInterrupt:
            print("\nOperation canceled.")

        except Exception as error:
            print(f"\nAn error occurred: {error}")

        if choice != "0":
            input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()