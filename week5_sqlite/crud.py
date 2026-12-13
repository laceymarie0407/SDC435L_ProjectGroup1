# Assignment: Week 5 - SQL GitHub Repository Tracker
# Purpose: Perform CRUD operations on repository records in SQLite.

import sqlite3
from pathlib import Path
from contextlib import closing

DB_FILE = Path(__file__).resolve().parent / 'github_archive.db'

# Open the existing database without accidentally creating an empty file.
def connect():
    connection = sqlite3.connect(DB_FILE.as_uri() + '?mode=rw', uri=True)
    connection.execute('PRAGMA foreign_keys = ON')
    return connection


# CREATE: Insert a new repository.
def createRecord():
    name = input('Repository name (owner/repository): ').strip()
    if not name:
        print('Repository name is required.')
        return
    try:
        watches = int(input('Watch count: '))
        if watches < 0:
            raise ValueError
        with closing(connect()) as connection, connection:
            connection.execute(
                'INSERT INTO repositories (name, watch_count) VALUES (?, ?)',
                (name, watches))
        print('Repository created successfully.')
    except ValueError:
        print('Watch count must be a nonnegative integer.')
    except sqlite3.Error as error:
        print(f'Unable to create repository: {error}')


# READ: Search for repositories by name or display all repositories.
def readRecords():
    name = input('Search repository name (blank for all): ').strip()
    try:
        with closing(connect()) as connection:
            records = connection.execute(
                'SELECT id, name, watch_count FROM repositories '
                'WHERE name LIKE ? ORDER BY name', (f'%{name}%',)).fetchall()
        if not records:
            print('No repositories found.')
        for record in records:
            print(f'ID: {record[0]} | Name: {record[1]} | Watches: {record[2]}')
    except sqlite3.Error as error:
        print(f'Unable to read repositories: {error}')


# UPDATE: Modify the name and watch count of an existing repository.
def updateRecord():
    try:
        repository_id = int(input('Repository ID: '))
        name = input('New repository name: ').strip()
        watches = int(input('New watch count: '))
        if not name or watches < 0:
            raise ValueError
        with closing(connect()) as connection, connection:
            cursor = connection.execute(
                'UPDATE repositories SET name = ?, watch_count = ? WHERE id = ?',
                (name, watches, repository_id))
        print('Repository updated successfully.' if cursor.rowcount else 'Repository not found.')
    except ValueError:
        print('Enter a valid ID, name and nonnegative watch count.')
    except sqlite3.Error as error:
        print(f'Unable to update repository: {error}')


# DELETE: Remove a repository after the user confirms the operation.
def deleteRecord():
    try:
        repository_id = int(input('Repository ID to delete: '))
        if input('Confirm deletion (yes/no): ').strip().lower() != 'yes':
            print('Deletion cancelled.')
            return
        with closing(connect()) as connection, connection:
            cursor = connection.execute(
                'DELETE FROM repositories WHERE id = ?', (repository_id,))
        print('Repository deleted successfully.' if cursor.rowcount else 'Repository not found.')
    except ValueError:
        print('Enter a valid repository ID.')
    except sqlite3.IntegrityError:
        print('Cannot delete repository because related records exist or a constraint prevents deletion.')
    except sqlite3.Error as error:
        print(f'Unable to delete repository: {error}')
