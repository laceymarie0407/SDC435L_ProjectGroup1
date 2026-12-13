# Author: Chris Lyles
# Date: December 11, 2026
# Assignment: SDC435L Week 5 - SQLite Integration
# Purpose: Display the ten repositories with the highest stored watch counts.

import sqlite3
from pathlib import Path
from contextlib import closing

DB_FILE = Path(__file__).resolve().parent / 'github_archive.db'


def repository_analysis():
    """Display the top ten repositories without modifying the database."""
    try:
        # Read-only mode prevents accidental changes or empty database creation.
        with closing(sqlite3.connect(DB_FILE.as_uri() + '?mode=ro', uri=True)) as connection:
            # Sort by watch count, then name and ID for consistent tie ordering.
            records = connection.execute(
                'SELECT name, watch_count FROM repositories '
                'WHERE watch_count IS NOT NULL '
                'ORDER BY watch_count DESC, name ASC, id ASC LIMIT 10'
            ).fetchall()
    except sqlite3.Error as error:
        print(f'Unable to load repository analysis: {error}')
        print('Ensure github_archive.db is initialized and in the same folder.')
        return

    print('\nTop 10 GitHub Repositories by Stored Watch Count')
    print('-' * 65)
    if not records:
        print('No repository watch counts found. Import data first.')
        return

    # Display ranked results with readable number formatting.
    for rank, (name, watches) in enumerate(records, start=1):
        print(f'{rank:>2}. {name} | Watches: {watches:,}')
    print('-' * 65)


# Allow this page to run independently or from the main application menu.
if __name__ == '__main__':
    repository_analysis()
