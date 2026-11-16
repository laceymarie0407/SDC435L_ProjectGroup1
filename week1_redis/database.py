"""
SDC435L - Advanced Databases
Week 1 - Redis Integration
GitHub Data Analysis Application

database.py
Handles Redis connections and GitHub Archive JSON imports.
"""

import json
import os
from pathlib import Path

import redis


REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0

EVENT_PREFIX = "github:event:"
EVENT_INDEX = "github:event_ids"


def connect_redis():
    """Connect to the Redis database."""

    try:
        connection = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            db=REDIS_DB,
            decode_responses=True
        )

        connection.ping()

        print("Successfully connected to Redis!")
        return connection

    except redis.exceptions.ConnectionError as error:
        print(f"Unable to connect to Redis: {error}")
        return None


def save_event(connection, event):
    """Save a GitHub event in Redis."""

    if not isinstance(event, dict):
        raise ValueError("GitHub event must be a JSON object.")

    event_id = event.get("id")

    if event_id is None or str(event_id).strip() == "":
        event_id = str(connection.incr("github:next_event_id"))
        event["id"] = event_id

    event_id = str(event_id)

    key = f"{EVENT_PREFIX}{event_id}"

    connection.set(key, json.dumps(event))
    connection.sadd(EVENT_INDEX, event_id)

    return event_id


def get_event(connection, event_id):
    """Retrieve a GitHub event by its ID."""

    key = f"{EVENT_PREFIX}{event_id}"

    stored_event = connection.get(key)

    if stored_event is None:
        return None

    return json.loads(stored_event)


def get_all_events(connection):
    """Retrieve all GitHub events stored in Redis."""

    events = []

    event_ids = connection.smembers(EVENT_INDEX)

    for event_id in sorted(event_ids):
        event = get_event(connection, event_id)

        if event is not None:
            events.append(event)

    return events


def import_json_file(connection, file_path):
    """Import GitHub Archive events from a JSON file."""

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
                        event = json.loads(line)
                        data.append(event)

                    except json.JSONDecodeError:
                        print("Skipping an invalid JSON line.")

            for event in data:

                if not isinstance(event, dict):
                    continue

                save_event(connection, event)
                imported_count += 1

        print(f"Successfully imported {imported_count} GitHub events.")

    except (OSError, ValueError, redis.RedisError) as error:
        print(f"Error importing JSON file: {error}")

    return imported_count


def count_events(connection):
    """Count the number of GitHub events stored in Redis."""

    return connection.scard(EVENT_INDEX)


if __name__ == "__main__":

    redis_connection = connect_redis()

    if redis_connection is not None:

        total_events = count_events(redis_connection)

        print(f"Total GitHub events currently stored: {total_events}")