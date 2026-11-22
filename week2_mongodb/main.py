"""
SDC435L - Advanced Databases
Week 2 - MongoDB Integration
GitHub Data Analysis Application

main.py

Main application menu for MongoDB repository management
and GitHub data analysis.
"""

from database import (
    connect_mongodb,
    import_json_file,
    count_repositories
)

from crud import (
    create_repository,
    read_repository,
    update_repository,
    delete_repository,
    display_all_repositories
)

from features import (
    analyze_most_watched,
    analyze_least_watched,
    analyze_longest_names
)


def display_menu():
    """Display the GitHub repository application menu."""

    print("\n========================================")
    print("       GITHUB REPOSITORY ANALYSIS")
    print("             WEEK 2 - MONGODB")
    print("========================================")

    print("1. Import GitHub Repository JSON Data")
    print("2. Create GitHub Repository")
    print("3. Read GitHub Repository")
    print("4. Update GitHub Repository")
    print("5. Delete GitHub Repository")
    print("6. Display GitHub Repositories")
    print("7. Most Watched GitHub Repositories")
    print("8. Least Watched GitHub Repositories")
    print("9. Longest GitHub Repository Names")
    print("10. Display Total Repository Count")
    print("0. Exit Application")

    print("========================================")


def main():
    """Run the MongoDB GitHub repository application."""

    collection = connect_mongodb()

    if collection is None:
        print("Unable to start application.")
        return

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            file_path = input(
                "Enter the path to your GitHub Repository JSON file: "
            ).strip()

            import_json_file(collection, file_path)

        elif choice == "2":

            create_repository(collection)

        elif choice == "3":

            read_repository(collection)

        elif choice == "4":

            update_repository(collection)

        elif choice == "5":

            delete_repository(collection)

        elif choice == "6":

            display_all_repositories(collection)

        elif choice == "7":

            analyze_most_watched(collection)

        elif choice == "8":

            analyze_least_watched(collection)

        elif choice == "9":

            analyze_longest_names(collection)

        elif choice == "10":

            total_repositories = count_repositories(collection)

            print(
                f"\nTotal GitHub Repositories: {total_repositories}"
            )

        elif choice == "0":

            print("\nThank you for using the GitHub Repository application!")
            print("Closing application...")
            break

        else:

            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()
