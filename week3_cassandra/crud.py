"""
Name: Steven McGraw
Course: SDC435L - Advanced Databases
Assignment: Week 3 - Cassandra Integration
Date: November 29, 2026

crud.py

Provides Create, Read, Update, and Delete operations
for GitHub repository data stored in Cassandra.
"""

from cassandra import DriverException

from database import get_all_repositories


def create_repository(session):
    """Create a new GitHub repository."""

    print("\n========== CREATE REPOSITORY ==========")

    repo_name = input("Enter repository name: ").strip()

    if not repo_name:
        print("Repository name is required.")
        return

    try:
        watch_count = int(input("Enter watch count: "))

        if watch_count < 0:
            print("Watch count cannot be negative.")
            return

        statement = session.prepare("""
            INSERT INTO repositories (repo_name, watch_count)
            VALUES (?, ?)
            IF NOT EXISTS
        """)

        result = session.execute(
            statement, (repo_name, watch_count)
        ).one()

        if result.applied:
            print("Repository created successfully!")
        else:
            print("Repository already exists.")

    except ValueError:
        print("Please enter a valid watch count.")

    except DriverException as error:
        print(f"Error creating repository: {error}")


def read_repository(session):
    """Retrieve a specific GitHub repository."""

    print("\n========== READ REPOSITORY ==========")

    repo_name = input("Enter repository name: ").strip()

    try:
        statement = session.prepare("""
            SELECT * FROM repositories
            WHERE repo_name = ?
        """)

        repository = session.execute(
            statement, (repo_name,)
        ).one()

        if repository:

            print(f"Repository: {repository.repo_name}")
            print(f"Watch Count: {repository.watch_count}")

        else:
            print("Repository not found.")

    except DriverException as error:
        print(f"Error retrieving repository: {error}")


def update_repository(session):
    """Update an existing repository's watch count."""

    print("\n========== UPDATE REPOSITORY ==========")

    repo_name = input("Enter repository name: ").strip()

    try:
        watch_count = int(input("Enter new watch count: "))

        if watch_count < 0:
            print("Watch count cannot be negative.")
            return

        statement = session.prepare("""
            UPDATE repositories
            SET watch_count = ?
            WHERE repo_name = ?
            IF EXISTS
        """)

        result = session.execute(
            statement, (watch_count, repo_name)
        ).one()

        if result.applied:
            print("Repository updated successfully!")
        else:
            print("Repository not found.")

    except ValueError:
        print("Please enter a valid watch count.")

    except DriverException as error:
        print(f"Error updating repository: {error}")


def delete_repository(session):
    """Delete a GitHub repository."""

    print("\n========== DELETE REPOSITORY ==========")

    repo_name = input("Enter repository name: ").strip()

    confirmation = input(
        "Are you sure you want to delete this repository? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Delete operation cancelled.")
        return

    try:
        statement = session.prepare("""
            DELETE FROM repositories
            WHERE repo_name = ?
            IF EXISTS
        """)

        result = session.execute(
            statement, (repo_name,)
        ).one()

        if result.applied:
            print("Repository deleted successfully!")
        else:
            print("Repository not found.")

    except DriverException as error:
        print(f"Error deleting repository: {error}")


def display_all_repositories(session):
    """Display GitHub repositories stored in Cassandra."""

    print("\n========== GITHUB REPOSITORIES ==========")

    try:
        repositories = get_all_repositories(session)

        if not repositories:
            print("No repositories found.")
            return

        for repository in repositories[:20]:

            print(
                f"Repository: {repository.repo_name} | "
                f"Watch Count: {repository.watch_count}"
            )

        print(f"\nTotal repositories: {len(repositories)}")
        print("Displaying up to 20 repositories.")

    except DriverException as error:
        print(f"Error displaying repositories: {error}")