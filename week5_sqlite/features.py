# Author: Christopher Lyles
# Date: December 13, 2026
# Assignment: SDC435L Week 5 - SQLite Integration
# Purpose: Analyze repository popularity, languages, and commit contributors.

import sqlite3
from database import connect


def repositoryAnalysis():
    # Connect to the shared SQLite database and run the analysis.
    connection = None
    print("\nTop 10 Repositories by Watch Count")
    print("-" * 60)
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT name, watch_count
            FROM repositories
            ORDER BY watch_count DESC, name ASC
            LIMIT 10
        """)
        # Retrieve and display the ranked results.
        records = cursor.fetchall()
        if not records:
            print("No records found. Import GitHub data using option 1 first.")
        for rank, (name, count) in enumerate(records, start=1):
            print(f"{rank:2}. {name} | Watches: {count:,}")
    except sqlite3.Error as error:
        print(f"Unable to complete analysis: {error}")
    finally:
        # Always release the database connection.
        if connection is not None:
            connection.close()


def languageAnalysis():
    # Connect to the shared SQLite database and run the analysis.
    connection = None
    print("\nTop 10 Programming Languages by Repository Usage")
    print("-" * 60)
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT language_name, COUNT(DISTINCT repository_id) AS total
            FROM languages
            GROUP BY language_name
            ORDER BY total DESC, language_name ASC
            LIMIT 10
        """)
        # Retrieve and display the ranked results.
        records = cursor.fetchall()
        if not records:
            print("No records found. Import GitHub data using option 1 first.")
        for rank, (name, count) in enumerate(records, start=1):
            print(f"{rank:2}. {name} | Repositories: {count:,}")
    except sqlite3.Error as error:
        print(f"Unable to complete analysis: {error}")
    finally:
        # Always release the database connection.
        if connection is not None:
            connection.close()


def contributorAnalysis():
    # Connect to the shared SQLite database and run the analysis.
    connection = None
    print("\nTop 10 Contributors by Distinct Commit Count")
    print("-" * 60)
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT TRIM(author_name), COUNT(DISTINCT commit_id) AS total
            FROM commits
            WHERE author_name IS NOT NULL AND TRIM(author_name) <> ''
            GROUP BY TRIM(author_name)
            ORDER BY total DESC, TRIM(author_name) ASC
            LIMIT 10
        """)
        # Retrieve and display the ranked results.
        records = cursor.fetchall()
        if not records:
            print("No records found. Import GitHub data using option 1 first.")
        for rank, (name, count) in enumerate(records, start=1):
            print(f"{rank:2}. {name} | Commits: {count:,}")
    except sqlite3.Error as error:
        print(f"Unable to complete analysis: {error}")
    finally:
        # Always release the database connection.
        if connection is not None:
            connection.close()

