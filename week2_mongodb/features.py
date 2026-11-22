"""
SDC435L - Advanced Databases
Week 2 - MongoDB Integration
GitHub Data Analysis Application

features.py

Provides three GitHub repository analysis features:
1. Most watched GitHub repositories
2. Least watched GitHub repositories
3. Longest GitHub repository names
"""


def analyze_most_watched(collection):
    """Display the 10 most watched GitHub repositories."""

    print("\n========== MOST WATCHED REPOSITORIES ==========")

    repositories = collection.find(
        {"repo_name": {"$exists": True}},
        {"_id": 0, "repo_name": 1, "watch_count": 1}
    )

    results = []

    for repository in repositories:

        try:
            watch_count = int(repository.get("watch_count", 0))

            results.append((
                repository.get("repo_name", "N/A"),
                watch_count
            ))

        except (ValueError, TypeError):
            continue

    results.sort(key=lambda item: item[1], reverse=True)

    print("\nTop 10 Most Watched Repositories:")

    for repo_name, watch_count in results[:10]:
        print(f"{repo_name}: {watch_count:,} watchers")


def analyze_least_watched(collection):
    """Display the 10 least watched GitHub repositories."""

    print("\n========== LEAST WATCHED REPOSITORIES ==========")

    repositories = collection.find(
        {"repo_name": {"$exists": True}},
        {"_id": 0, "repo_name": 1, "watch_count": 1}
    )

    results = []

    for repository in repositories:

        try:
            watch_count = int(repository.get("watch_count", 0))

            results.append((
                repository.get("repo_name", "N/A"),
                watch_count
            ))

        except (ValueError, TypeError):
            continue

    results.sort(key=lambda item: item[1])

    print("\nTop 10 Least Watched Repositories:")

    for repo_name, watch_count in results[:10]:
        print(f"{repo_name}: {watch_count:,} watchers")


def analyze_longest_names(collection):
    """Display the 10 GitHub repositories with the longest names."""

    print("\n========== LONGEST REPOSITORY NAMES ==========")

    repositories = collection.find(
        {"repo_name": {"$exists": True}},
        {"_id": 0, "repo_name": 1}
    )

    results = []

    for repository in repositories:

        repo_name = repository.get("repo_name", "")

        if isinstance(repo_name, str) and repo_name:

            results.append((
                repo_name,
                len(repo_name)
            ))

    results.sort(key=lambda item: item[1], reverse=True)

    print("\nTop 10 Longest Repository Names:")

    for repo_name, name_length in results[:10]:
        print(f"{repo_name}: {name_length} characters")
