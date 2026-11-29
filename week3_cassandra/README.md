# Week 3 - Cassandra Integration

Python application integrating Cassandra with the GitHub Archive dataset.

## Project Files
- database.py - Cassandra connection, table creation, and JSON imports
- crud.py - Create, Read, Update, and Delete operations
- features.py - Three additional GitHub data analysis features
- main.py - Main application menu and integration
- requirements.txt - Required Python dependencies

## Application Features
- Connect to a Cassandra database.
- Create the required keyspace and tables.
- Import GitHub Archive JSON data.
- Create repository records.
- Read repository records.
- Update repository records.
- Delete repository records.
- Display stored repositories.
- Provide an interactive application menu.

## Additional Features
1. Trending repositories based on commit activity.
2. Programming language distribution.
3. Analysis of repository file changes.

## Technology Requirements
- Python 3.9
- Apache Cassandra 4.0.7
- cassandra-driver 3.25.0
- GitHub Archive dataset
- Ubuntu or Windows Subsystem for Linux (WSL)

## Dependencies

Install the required Python dependencies:

    pip install -r requirements.txt

## Dataset Files

The application uses the existing GitHub Archive datasets
located in the week1_redis/data directory:

- Sample_Repos.json
- Sample_Commits.json
- Languages.json

## Running the Application

1. Start the Apache Cassandra server.
2. Navigate to the week3_cassandra directory.
3. Activate the Python virtual environment.
4. Install the required dependencies.
5. Run the following command:

       python main.py

6. Select an option from the application menu.

## Status
Implementation complete. Application testing pending.