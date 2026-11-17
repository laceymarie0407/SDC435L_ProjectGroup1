"""
SDC435L - Advanced Databases
Week 1 - Redis Integration

crud.py
Handles Create, Read, Update, and Delete operations
for GitHub Archive events stored in Redis.
"""

import json
import uuid

from database import (
    EVENT_INDEX,
    EVENT_PREFIX,
    get_all_events,
    get_event,
    save_event,
)


def create_event(connection):
    """Create a new GitHub event."""

    print("\n========== CREATE EVENT ==========")

    event_id = str(uuid.uuid4())

    event_type = input("Enter event type (PushEvent, IssuesEvent, etc.): ").strip()
    username = input("Enter GitHub username: ").strip()
    repository = input("Enter repository name: ").strip()

    if not event_type or not username or not repository:
        print("All fields are required.")
        return

    event = {
        "id": event_id,
        "type": event_type,
        "actor": {
            "login": username
        },
        "repo": {
            "name": repository
        }
    }

    save_event(connection, event)

    print("\nEvent created successfully!")
    print(f"Event ID: {event_id}")


def read_event(connection):
    """Read a GitHub event by its ID."""

    print("\n========== READ EVENT ==========")

    event_id = input("Enter event ID: ").strip()

    if not event_id:
        print("Event ID cannot be empty.")
        return

    event = get_event(connection, event_id)

    if event is None:
        print("Event not found.")
        return

    print("\nEvent Details:")
    print(json.dumps(event, indent=4))


def view_all_events(connection):
    """Display stored GitHub events."""

    print("\n========== ALL EVENTS ==========")

    events = get_all_events(connection)

    if not events:
        print("No GitHub events found.")
        return

    print(f"\nTotal events: {len(events)}")

    for event in events[:25]:

        print("-" * 50)

        print(f"ID: {event.get('id', 'Unknown')}")
        print(f"Type: {event.get('type', 'Unknown')}")

        actor = event.get("actor") or {}
        repo = event.get("repo") or {}

        print(f"User: {actor.get('login', 'Unknown')}")
        print(f"Repository: {repo.get('name', 'Unknown')}")

    if len(events) > 25:
        print(f"\nShowing 25 of {len(events)} events.")


def update_event(connection):
    """Update an existing GitHub event."""

    print("\n========== UPDATE EVENT ==========")

    event_id = input("Enter event ID to update: ").strip()

    event = get_event(connection, event_id)

    if event is None:
        print("Event not found.")
        return

    print("\nLeave a field blank to keep its current value.")

    current_type = event.get("type", "")

    actor = event.get("actor") or {}
    repo = event.get("repo") or {}

    current_username = actor.get("login", "")
    current_repository = repo.get("name", "")

    new_type = input(f"Event type [{current_type}]: ").strip()
    new_username = input(f"Username [{current_username}]: ").strip()
    new_repository = input(f"Repository [{current_repository}]: ").strip()

    if new_type:
        event["type"] = new_type

    if new_username:
        actor["login"] = new_username
        event["actor"] = actor

    if new_repository:
        repo["name"] = new_repository
        event["repo"] = repo

    save_event(connection, event)

    print("\nEvent updated successfully!")


def delete_event(connection):
    """Delete a GitHub event from Redis."""

    print("\n========== DELETE EVENT ==========")

    event_id = input("Enter event ID to delete: ").strip()

    event = get_event(connection, event_id)

    if event is None:
        print("Event not found.")
        return

    confirmation = input("Are you sure you want to delete this event? (y/n): ").strip().lower()

    if confirmation != "y":
        print("Deletion canceled.")
        return

    key = f"{EVENT_PREFIX}{event_id}"

    with connection.pipeline() as pipeline:
        pipeline.delete(key)
        pipeline.srem(EVENT_INDEX, event_id)
        pipeline.execute()

    print("\nEvent deleted successfully!")


if __name__ == "__main__":
    print("CRUD module loaded successfully.")
    print("Run main.py to access the CRUD menu.")