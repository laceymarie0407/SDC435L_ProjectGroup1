"""
SDC435L - Advanced Databases
Week 2 - MongoDB Integration
GitHub Data Analysis Application

crud.py

Provides Create, Read, Update, and Delete operations
for GitHub repositories stored in MongoDB.
"""

from database import save_repository, get_repository


def create_repository(collection):
    """Create a new GitHub repository."""

    print("\n========== CREATE REPOSITORY ==========")

    repo_name = input("Enter Repository Name: ").strip()
    watch_count = input("Enter Watch Count: ").strip()

    if not repo_name:
        print("Repository name is required.")
        return

    if get_repository(collection, repo_name) is not None:
        print("A repository with this name already exists.")
        return

    try:
        watch_count = int(watch_count)

        if watch_count < 0:
            print("Watch count cannot be negative.")
            return

    except ValueError:
        print("Watch count must be a valid number.")
        return

    repository = {
        "repo_name": repo_name,
        "watch_count": watch_count
    }

    save_repository(collection, repository)

    print("GitHub repository successfully created!")


def read_repository(collection):
    """Read a GitHub repository from MongoDB."""

    print("\n========== READ REPOSITORY ==========")

    repo_name = input("Enter Repository Name: ").strip()

    repository = get_repository(collection, repo_name)

    if repository is None:
        print("Repository not found.")
        return

    print("\nRepository Details:")
    print(f"Repository Name: {repository.get('repo_name')}")
    print(f"Watch Count: {repository.get('watch_count')}")


def update_repository(collection):
    """Update an existing GitHub repository."""

    print("\n========== UPDATE REPOSITORY ==========")

    repo_name = input("Enter Repository Name to update: ").strip()

    repository = get_repository(collection, repo_name)

    if repository is None:
        print("Repository not found.")
        return

    new_watch_count = input("Enter New Watch Count: ").strip()

    try:
        new_watch_count = int(new_watch_count)

        if new_watch_count < 0:
            print("Watch count cannot be negative.")
            return

    except ValueError:
        print("Watch count must be a valid number.")
        return

    result = collection.update_one(
        {"repo_name": repo_name},
        {"$set": {"watch_count": new_watch_count}}
    )

    if result.modified_count > 0:
        print("GitHub repository successfully updated!")
    else:
        print("No changes were made.")


def delete_repository(collection):
    """Delete a GitHub repository from MongoDB."""

    print("\n========== DELETE REPOSITORY ==========")

    repo_name = input("Enter Repository Name to delete: ").strip()

    result = collection.delete_one(
        {"repo_name": repo_name}
    )

    if result.deleted_count > 0:
        print("GitHub repository successfully deleted!")
    else:
        print("Repository not found.")


def display_all_repositories(collection):
    """Display a sample of GitHub repositories."""

    print("\n========== GITHUB REPOSITORIES ==========")

    repositories = collection.find(
        {},
        {"_id": 0}
    ).limit(20)

    found = False

    for repository in repositories:

        found = True

        print(f"\nRepository: {repository.get('repo_name', 'N/A')}")
        print(f"Watch Count: {repository.get('watch_count', 'N/A')}")
        print("-----------------------------------")

    if not found:
        print("No GitHub repositories found.")
