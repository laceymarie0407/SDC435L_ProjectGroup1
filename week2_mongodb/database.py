"""
SDC435L - Advanced Databases
Week 2 - MongoDB Integration
GitHub Data Analysis Application

database.py

Handles MongoDB connections and GitHub repository JSON imports.
"""

import json
from pathlib import Path

from pymongo import MongoClient
from pymongo.errors import PyMongoError


MONGO_HOST = "localhost"
MONGO_PORT = 27017
MONGO_DB = "github_archive"
MONGO_COLLECTION = "events"


def connect_mongodb():
    """Connect to the MongoDB database."""

    try:
        client = MongoClient(
            host=MONGO_HOST,
            port=MONGO_PORT,
            serverSelectionTimeoutMS=5000
        )

        client.admin.command("ping")

        database = client[MONGO_DB]
        collection = database[MONGO_COLLECTION]

        print("Successfully connected to MongoDB!")
        return collection

    except PyMongoError as error:
        print(f"Unable to connect to MongoDB: {error}")
        return None


def save_repository(collection, repository):
    """Save a GitHub repository in MongoDB."""

    if not isinstance(repository, dict):
        raise ValueError("Repository must be a JSON object.")

    repo_name = repository.get("repo_name")

    if not repo_name or not str(repo_name).strip():
        raise ValueError("Repository name is required.")

    repo_name = str(repo_name).strip()

    try:
        watch_count = int(repository.get("watch_count", 0))

        if watch_count < 0:
            raise ValueError("Watch count cannot be negative.")

    except (TypeError, ValueError):
        raise ValueError("Watch count must be a valid nonnegative integer.")

    repository = {
        "repo_name": repo_name,
        "watch_count": watch_count
    }

    collection.replace_one(
        {"repo_name": repo_name},
        repository,
        upsert=True
    )

    return repo_name


def get_repository(collection, repo_name):
    """Retrieve a GitHub repository by name."""

    return collection.find_one(
        {"repo_name": repo_name},
        {"_id": 0}
    )


def get_all_repositories(collection):
    """Retrieve all GitHub repositories stored in MongoDB."""

    return list(collection.find({}, {"_id": 0}))


def import_json_file(collection, file_path):
    """Import GitHub repository data from a JSON file."""

    file_path = Path(file_path)

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return 0

    imported_count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:

            content = file.read().strip()

            if not content:
                print("The selected JSON file is empty.")
                return 0

            try:
                data = json.loads(content)

                if isinstance(data, dict):
                    data = [data]

                if not isinstance(data, list):
                    print("Unsupported JSON structure.")
                    return 0

            except json.JSONDecodeError:

                data = []

                for line in content.splitlines():

                    if not line.strip():
                        continue

                    try:
                        data.append(json.loads(line))

                    except json.JSONDecodeError:
                        print("Skipping an invalid JSON line.")

            for repository in data:

                if not isinstance(repository, dict):
                    continue

                try:
                    save_repository(collection, repository)
                    imported_count += 1

                except ValueError:
                    print("Skipping an invalid repository record.")

        print(f"Successfully imported {imported_count} repositories.")

    except (OSError, PyMongoError) as error:
        print(f"Error importing JSON file: {error}")

    return imported_count


def count_repositories(collection):
    """Count the GitHub repositories stored in MongoDB."""

    return collection.count_documents({})


if __name__ == "__main__":

    mongo_collection = connect_mongodb()

    if mongo_collection is not None:

        total = count_repositories(mongo_collection)

        print(f"Total GitHub repositories currently stored: {total}")