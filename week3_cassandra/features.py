"""
Name: Steven McGraw
Course: SDC435L - Advanced Databases
Assignment: Week 3 - Cassandra Integration
Date: November 29, 2026

features.py

Provides three GitHub Archive data analysis features
using data stored in Cassandra.
"""

from collections import Counter

from cassandra import DriverException

from database import (
    get_all_commits,
    get_all_languages
)


def analyze_trending_repositories(session):
    """Identify trending repositories based on commit activity."""

    print("\n========== TRENDING REPOSITORIES ==========")

    try:
        commits = get_all_commits(session)

        if not commits:
            print("No commit data found.")
            return

        repository_counts = Counter()

        for commit in commits:

            if commit.repo_name:
                repository_counts[commit.repo_name] += 1

        print("\nTop 10 repositories by commit activity:\n")

        for rank, (repository, count) in enumerate(
            repository_counts.most_common(10), start=1
        ):

            print(f"{rank}. {repository}: {count:,} commits")

        print(f"\nTotal commits analyzed: {len(commits):,}")

    except DriverException as error:
        print(f"Error analyzing repositories: {error}")


def analyze_language_distribution(session):
    """Analyze programming language distribution by total bytes."""

    print("\n========== PROGRAMMING LANGUAGE DISTRIBUTION ==========")

    try:
        languages = get_all_languages(session)

        if not languages:
            print("No programming language data found.")
            return

        language_totals = Counter()

        for language in languages:

            if language.language_name:
                language_totals[language.language_name] += (
                    language.bytes or 0
                )

        total_bytes = sum(language_totals.values())

        if total_bytes == 0:
            print("No programming language bytes found.")
            return

        print("\nTop 10 programming languages by total bytes:\n")

        for rank, (language, byte_count) in enumerate(
            language_totals.most_common(10), start=1
        ):

            percentage = (byte_count / total_bytes) * 100

            print(
                f"{rank}. {language}: "
                f"{byte_count:,} bytes "
                f"({percentage:.2f}%)"
            )

        print(f"\nTotal languages identified: {len(language_totals)}")
        print(f"Total bytes analyzed: {total_bytes:,}")

    except DriverException as error:
        print(f"Error analyzing programming languages: {error}")


def analyze_file_changes(session):
    """Identify repositories with the most file changes."""

    print("\n========== FILE CHANGE ANALYSIS ==========")

    try:
        commits = get_all_commits(session)

        if not commits:
            print("No commit data found.")
            return

        file_change_counts = Counter()

        for commit in commits:

            if commit.repo_name:
                file_change_counts[commit.repo_name] += (
                    commit.file_changes or 0
                )

        print("\nTop 10 repositories by total file changes:\n")

        for rank, (repository, changes) in enumerate(
            file_change_counts.most_common(10), start=1
        ):

            print(f"{rank}. {repository}: {changes:,} file changes")

        total_changes = sum(file_change_counts.values())

        print(f"\nTotal commits analyzed: {len(commits):,}")
        print(f"Total file changes analyzed: {total_changes:,}")

    except DriverException as error:
        print(f"Error analyzing file changes: {error}")