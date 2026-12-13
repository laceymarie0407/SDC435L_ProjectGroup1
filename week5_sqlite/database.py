# Assignment: Week 5 - SQLite GitHub Repository Tracker
# Purpose: Connect to SQLite, create relational tables,
# and import GitHub Archive JSON data.

import sqlite3  # Connect to and interact with SQLite.
import json     # Read and process JSON data.
from pathlib import Path  # Locate project files.


# Define the location of the SQLite database.
# The database will be created in the week5_sqlite folder.
DB_FILE = Path(__file__).resolve().parent / "github_archive.db"


# Navigate to the main project folder and locate
# the existing JSON datasets in week1_redis/data.
DATA_FOLDER = (
    Path(__file__).resolve().parent.parent
    / "week1_redis"
    / "data"
)
# Establish a connection to the SQLite database.
def connect():

    # Create the database if it does not already exist.
    # Wait up to 10 seconds if the database is locked.
    connection = sqlite3.connect(DB_FILE, timeout=10)

    # Enable foreign key constraints to maintain
    # relationships between tables.
    connection.execute("PRAGMA foreign_keys = ON")

    # Enable Write-Ahead Logging (WAL) to improve
    # concurrent read and write operations.
    connection.execute("PRAGMA journal_mode = WAL")

    # Return the active database connection.
    return connection
# Create the relational database tables.
def createTables():

    # Connect to the database and create a cursor
    # to execute SQL statements.
    connection = connect()
    cursor = connection.cursor()

    try:

        # Create the repositories table.
        # Each repository has a unique ID and name.
        # Watch counts cannot be negative.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS repositories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                watch_count INTEGER NOT NULL DEFAULT 0
                    CHECK (watch_count >= 0)
            )
        """)

        # Create the commits table.
        # A commit may belong to multiple repositories.
        # The composite primary key prevents duplicate
        # commits within the same repository.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS commits (
                commit_id TEXT NOT NULL,
                repository_id INTEGER NOT NULL,
                author_name TEXT,
                message TEXT,
                PRIMARY KEY (commit_id, repository_id),
                FOREIGN KEY (repository_id)
                    REFERENCES repositories(id)
                    ON DELETE CASCADE
            )
        """)

        # Create the languages table.
        # A repository can contain multiple languages.
        # The composite primary key prevents duplicate
        # language entries for the same repository.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS languages (
                repository_id INTEGER NOT NULL,
                language_name TEXT NOT NULL,
                bytes INTEGER,
                PRIMARY KEY (repository_id, language_name),
                FOREIGN KEY (repository_id)
                    REFERENCES repositories(id)
                    ON DELETE CASCADE
            )
        """)

        # Save the database changes.
        connection.commit()

        print("Database tables created successfully.")

    finally:

        # Close the database connection.
        connection.close()
# Import repository records from the JSON dataset.
def importRepositories(cursor):

    print("Importing repository data...")

    # Open the repository JSON file.
    with open(DATA_FOLDER / "Sample_Repos.json",
              "r", encoding="utf-8") as file:

        # Read and process each JSON record.
        for line in file:

            # Convert the JSON record into a Python dictionary.
            data = json.loads(line)

            # Insert the repository name and watch count.
            # Ignore duplicate repository names.
            # Use 0 if the watch_count field is missing.
            cursor.execute("""
                INSERT OR IGNORE INTO repositories
                (name, watch_count)
                VALUES (?, ?)
            """, (
                data["repo_name"],
                data.get("watch_count", 0)
            ))

    print("Repository import completed.")
# Import commit records from the JSON dataset.
def importCommits(cursor):

    print("Importing commit data...")

    # Open the commit JSON file.
    with open(DATA_FOLDER / "Sample_Commits.json",
              "r", encoding="utf-8") as file:

        for line in file:

            # Convert the JSON record into a dictionary.
            data = json.loads(line)

            # Retrieve the repository names.
            repositories = data["repo_name"]

            # Convert a single repository name into a list
            # so both JSON formats can be processed.
            if isinstance(repositories, str):
                repositories = [repositories]

            # Process each associated repository.
            for repository in repositories:

                # Insert commit information using the
                # associated repository ID.
                cursor.execute("""
                    INSERT OR IGNORE INTO commits
                    (commit_id, repository_id,
                     author_name, message)

                    SELECT ?, id, ?, ?
                    FROM repositories
                    WHERE name = ?
                """, (
                    data["commit"],
                    (data.get("author") or {}).get("name", ""),
                    data.get("message", ""),
                    repository
                ))

    print("Commit import completed.")
# Import programming language records from the JSON dataset.
def importLanguages(cursor):

    print("Importing programming language data...")

    # Open the programming language JSON file.
    with open(DATA_FOLDER / "Languages.json",
              "r", encoding="utf-8") as file:

        # Read each repository's language information.
        for line in file:

            data = json.loads(line)

            # A repository may contain multiple languages.
            # Loop through each language in the record.
            for language in data.get("language", []):

                # Insert the language name and byte count.
                # Retrieve the associated repository ID.
                # Ignore duplicate repository-language entries.
                cursor.execute("""
                    INSERT OR IGNORE INTO languages
                    (repository_id, language_name, bytes)

                    SELECT id, ?, ?
                    FROM repositories
                    WHERE name = ?
                """, (
                    language["name"],
                    language.get("bytes", 0),
                    data["repo_name"]
                ))

    print("Language import completed.")
# Coordinate the import of all three JSON datasets.
def importData():

    # Establish the database connection.
    connection = connect()
    cursor = connection.cursor()

    try:

        # Import repositories first because commits
        # and languages depend on repository IDs.
        importRepositories(cursor)
        importCommits(cursor)
        importLanguages(cursor)

        # Commit all imported records to the database.
        connection.commit()

        print("All datasets imported successfully.")

    except (sqlite3.Error, OSError, ValueError,
            KeyError, TypeError) as error:

        # Reverse uncommitted changes if an error occurs.
        # This prevents a partially completed import.
        connection.rollback()

        print(f"Import failed: {error}")

    finally:

        # Close the database connection.
        connection.close()
# Execute database setup and import when this
# Python file is run directly.
if __name__ == "__main__":

    createTables()
    importData()
