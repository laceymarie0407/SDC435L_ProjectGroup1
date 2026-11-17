"""
SDC435L - Advanced Databases
Week 1 - Redis Integration

features.py

Provides three GitHub Archive data analysis features:

1. Most common GitHub event types
2. Most active GitHub users
3. Most active GitHub repositories

Supports standard GitHub Archive events and
GitHub Archive sample commit records.
"""

from collections import Counter

from database import get_all_events


def get_event_type(event):
    """Identify the event type based on available fields."""

    event_type = event.get("type")

    if event_type:
        return str(event_type)

    # Sample_Commits.json contains commit records
    if "commit" in event or "committer" in event:
        return "Commit Record"

    return "Unknown"


def get_username(event):
    """Extract a username or author name from an event."""

    # Standard GitHub Archive event
    actor = event.get("actor")

    if isinstance(actor, dict):
        username = actor.get("login")

        if username:
            return str(username)

    elif isinstance(actor, str) and actor.strip():
        return actor.strip()

    # Sample commit dataset
    author = event.get("author")

    if isinstance(author, dict):
        username = (
            author.get("login")
            or author.get("name")
            or author.get("email")
        )

        if username:
            return str(username)

    elif isinstance(author, str) and author.strip():
        return author.strip()

    # Alternative commit structure
    committer = event.get("committer")

    if isinstance(committer, dict):
        username = (
            committer.get("login")
            or committer.get("name")
            or committer.get("email")
        )

        if username:
            return str(username)

    return "Unknown"


def get_repository_name(event):
    """Extract a repository name from an event."""

    # Standard GitHub Archive event
    repo = event.get("repo")

    if isinstance(repo, dict):
        repository_name = (
            repo.get("name")
            or repo.get("full_name")
        )

        if repository_name:
            return str(repository_name)

    elif isinstance(repo, str) and repo.strip():
        return repo.strip()

    # Sample repository datasets
    repository_name = (
        event.get("repo_name")
        or event.get("repository_name")
    )

    if repository_name:
        return str(repository_name)

    # Alternative repository structure
    repository = event.get("repository")

    if isinstance(repository, dict):
        repository_name = (
            repository.get("full_name")
            or repository.get("name")
        )

        if repository_name:
            return str(repository_name)

    elif isinstance(repository, str) and repository.strip():
        return repository.strip()

    return "Unknown"


def analyze_event_types(connection):
    """Analyze the most common GitHub event types."""

    print("\n========== GITHUB EVENT TYPE ANALYSIS ==========")

    events = get_all_events(connection)

    if not events:
        print("No GitHub events found. Import data first.")
        return

    event_types = Counter()

    for event in events:
        event_type = get_event_type(event)
        event_types[event_type] += 1

    print(f"\nTotal records analyzed: {len(events)}")
    print("\nMost Common GitHub Event Types:")
    print("-" * 50)

    for event_type, count in event_types.most_common(10):

        percentage = (count / len(events)) * 100

        print(
            f"{event_type:<25} "
            f"{count:>6} ({percentage:.2f}%)"
        )

    print("-" * 50)


def analyze_active_users(connection):
    """Identify the most active GitHub users or authors."""

    print("\n========== MOST ACTIVE GITHUB USERS ==========")

    events = get_all_events(connection)

    if not events:
        print("No GitHub events found. Import data first.")
        return

    user_activity = Counter()

    for event in events:
        username = get_username(event)
        user_activity[username] += 1

    print(f"\nTotal records analyzed: {len(events)}")
    print("\nTop 10 Most Active GitHub Users/Authors:")
    print("-" * 55)

    for username, count in user_activity.most_common(10):

        print(
            f"{username:<35} "
            f"{count:>6} records"
        )

    print("-" * 55)


def analyze_active_repositories(connection):
    """Identify the most active GitHub repositories."""

    print("\n========== MOST ACTIVE REPOSITORIES ==========")

    events = get_all_events(connection)

    if not events:
        print("No GitHub events found. Import data first.")
        return

    repository_activity = Counter()

    for event in events:
        repository_name = get_repository_name(event)
        repository_activity[repository_name] += 1

    print(f"\nTotal records analyzed: {len(events)}")
    print("\nTop 10 Most Active GitHub Repositories:")
    print("-" * 65)

    for repository_name, count in repository_activity.most_common(10):

        print(
            f"{repository_name:<50} "
            f"{count:>6} records"
        )

    print("-" * 65)

    if repository_activity.get("Unknown", 0) > 0:

        print(
            "\nNote: Some records do not contain "
            "repository information."
        )


if __name__ == "__main__":

    print("GitHub data analysis module loaded successfully.")
    print("Run main.py to access the analysis features.")