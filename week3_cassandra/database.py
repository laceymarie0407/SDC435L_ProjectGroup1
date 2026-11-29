"""
Name: Steven McGraw
Course: SDC435L - Advanced Databases
Assignment: Week 3 - Cassandra Integration
Date: November 29, 2026

database.py

Handles Cassandra connections, table creation,
and GitHub Archive JSON data imports.
"""

import json
from pathlib import Path

from cassandra.cluster import Cluster
from cassandra import DriverException


CASSANDRA_HOST = "127.0.0.1"
CASSANDRA_PORT = 9042
CASSANDRA_KEYSPACE = "github_archive"

DATA_FOLDER = (
    Path(__file__).resolve().parent.parent
    / "week1_redis"
    / "data"
)


def connect_cassandra():
    """Connect to the Cassandra database."""

    try:
        cluster = Cluster(
            [CASSANDRA_HOST],
            port=CASSANDRA_PORT
        )

        session = cluster.connect()

        session.execute("""
            CREATE KEYSPACE IF NOT EXISTS github_archive
            WITH replication = {
                'class': 'SimpleStrategy',
                'replication_factor': 1
            }
        """)

        session.set_keyspace(CASSANDRA_KEYSPACE)

        print("Successfully connected to Cassandra!")

        return cluster, session

    except DriverException as error:
        print(f"Unable to connect to Cassandra: {error}")
        return None, None


def create_tables(session):
    """Create the Cassandra database tables."""

    session.execute("""
        CREATE TABLE IF NOT EXISTS repositories (
            repo_name text PRIMARY KEY,
            watch_count bigint
        )
    """)

    session.execute("""
        CREATE TABLE IF NOT EXISTS commits (
            commit_id text PRIMARY KEY,
            repo_name text,
            author_name text,
            message text,
            file_changes int
        )
    """)

    session.execute("""
        CREATE TABLE IF NOT EXISTS languages (
            repo_name text,
            language_name text,
            bytes bigint,
            PRIMARY KEY (repo_name, language_name)
        )
    """)

    print("Cassandra tables created successfully!")


def import_repositories(session, file_path, limit=5000):
    """Import GitHub repository data."""

    statement = session.prepare("""
        INSERT INTO repositories (repo_name, watch_count)
        VALUES (?, ?)
    """)

    count = 0

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            if count >= limit:
                break

            try:
                repository = json.loads(line)

                session.execute(statement, (
                    repository["repo_name"],
                    int(repository.get("watch_count", 0))
                ))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported {count} repositories.")

    return count


def import_commits(session, file_path, limit=5000):
    """Import GitHub commit data."""

    statement = session.prepare("""
        INSERT INTO commits (
            commit_id,
            repo_name,
            author_name,
            message,
            file_changes
        )
        VALUES (?, ?, ?, ?, ?)
    """)

    count = 0

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            if count >= limit:
                break

            try:
                commit = json.loads(line)

                session.execute(statement, (
                    commit["commit"],
                    commit["repo_name"],
                    (commit.get("author") or {}).get("name", ""),
                    commit.get("message", ""),
                    len(commit.get("difference") or [])
                ))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported {count} commits.")

    return count


def import_languages(session, file_path, limit=5000):
    """Import GitHub programming language data."""

    statement = session.prepare("""
        INSERT INTO languages (
            repo_name,
            language_name,
            bytes
        )
        VALUES (?, ?, ?)
    """)

    count = 0

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            if count >= limit:
                break

            try:
                repository = json.loads(line)

                for language in repository.get("language", []):

                    session.execute(statement, (
                        repository["repo_name"],
                        language["name"],
                        int(language.get("bytes", 0))
                    ))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported language data "
          f"from {count} repository records.")

    return count


def import_all_data(session):
    """Import all three GitHub JSON datasets."""

    print("\nImporting GitHub Archive data...")

    import_repositories(
        session,
        DATA_FOLDER / "Sample_Repos.json"
    )

    import_commits(
        session,
        DATA_FOLDER / "Sample_Commits.json"
    )

    import_languages(
        session,
        DATA_FOLDER / "Languages.json"
    )

    print("\nData import completed successfully!")


def get_all_repositories(session):
    """Retrieve all GitHub repositories."""

    return list(session.execute(
        "SELECT * FROM repositories"
    ))


def get_all_commits(session):
    """Retrieve all GitHub commits."""

    return list(session.execute(
        "SELECT * FROM commits"
    ))


def get_all_languages(session):
    """Retrieve all programming language records."""

    return list(session.execute(
        "SELECT * FROM languages"
    ))


if __name__ == "__main__":

    cluster, session = connect_cassandra()

    if session is not None:

        try:
            create_tables(session)
            import_all_data(session)

        finally:
            cluster.shutdown()