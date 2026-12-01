"""
Name: Steven McGraw
Course: SDC435L - Advanced Databases
Assignment: Week 3 - Cassandra Integration
Date: November 29, 2026

main.py

Provides an interactive menu for managing and analyzing
GitHub Archive data stored in Cassandra.
"""

from datetime import datetime

from cassandra import DriverException

from database import (
    connect_cassandra,
    create_tables,
    import_all_data
)

from crud import (
    create_repository,
    read_repository,
    update_repository,
    delete_repository,
    display_all_repositories
)

from features import (
    analyze_trending_repositories,
    analyze_language_distribution,
    analyze_file_changes
)


def display_menu():
    """Display the main application menu."""

    print("\n==========================================")
    print("    GITHUB DATA ANALYSIS APPLICATION")
    print("        Week 3 - Cassandra Integration")
    print("==========================================")

    print("1. Import GitHub Archive data")
    print("2. Create a repository")
    print("3. Read a repository")
    print("4. Update a repository")
    print("5. Delete a repository")
    print("6. Display all repositories")
    print("7. Analyze trending repositories")
    print("8. Analyze programming language distribution")
    print("9. Analyze file changes")
    print("10. Exit the application")

    print("==========================================")


def main():
    """Run the GitHub data analysis application."""

    print("Name: Steven McGraw")
    print("Student ID: stemcg2613")
    print("SDC435L - Advanced Databases")
    print("Week 3 - Cassandra Integration")

    print(
        "System Date and Time:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    # Connect to the Cassandra database
    cluster, session = connect_cassandra()

    if session is None:
        print("Application could not connect to Cassandra.")
        return

    try:

        # Create the required database tables
        create_tables(session)

        # Display the menu until the user exits
        while True:

            display_menu()

            choice = input(
                "\nEnter your selection: "
            ).strip()

            try:

                # Import GitHub Archive JSON data
                if choice == "1":
                    import_all_data(session)

                # Create a repository
                elif choice == "2":
                    create_repository(session)

                # Read a repository
                elif choice == "3":
                    read_repository(session)

                # Update a repository
                elif choice == "4":
                    update_repository(session)

                # Delete a repository
                elif choice == "5":
                    delete_repository(session)

                # Display stored repositories
                elif choice == "6":
                    display_all_repositories(session)

                # Feature 1: Trending repositories
                elif choice == "7":
                    analyze_trending_repositories(session)

                # Feature 2: Programming language distribution
                elif choice == "8":
                    analyze_language_distribution(session)

                # Feature 3: File change analysis
                elif choice == "9":
                    analyze_file_changes(session)

                # Exit the application
                elif choice == "10":
                    print("\nExiting the application.")
                    print("Thank you for using the program!")
                    break

                else:
                    print("Invalid selection. Please try again.")

            except (DriverException, OSError, ValueError) as error:
                print(f"Operation failed: {error}")

    except KeyboardInterrupt:
        print("\nApplication interrupted.")

    except DriverException as error:
        print(f"Cassandra error: {error}")

    finally:

        # Close the Cassandra database connection
        cluster.shutdown()

        print("Cassandra connection closed.")


if __name__ == "__main__":
    main()