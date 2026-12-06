# Week 4 - Neo4j Integration

Python application integrating Neo4j with the GitHub Archive dataset.

## Project Files
- Week 4 Python application - Neo4j connection, database initialization, JSON imports, CRUD operations, additional features, and main application menu.
- README.md - Project documentation and technology requirements.

## Application Features
- Connect to a Neo4j database.
- Create uniqueness constraints for node identifiers.
- Import GitHub Archive JSON data.
- Model data using nodes and relationships.
- Create repository and contributor records.
- Read repository records.
- Update repository descriptions.
- Delete repository records and associated relationships.
- Display repository information, contributors, and programming languages.
- Provide an interactive application menu.

## Additional Features
1. Contributor collaboration based on shared repositories.
2. Repository similarities based on shared contributors.
3. Most active contributors based on imported commit activity.

## Technology Requirements
- Python 3
- Neo4j
- Neo4j Desktop
- Neo4j Python driver
- GitHub Archive dataset

## Dependencies

Install the required Python dependency:

    pip install neo4j

## Dataset Files

The application uses the existing GitHub Archive datasets located in the week1_redis/data directory:

- Sample_Repos.json
- Sample_Commits.json
- Languages.json

The application imports up to 5,000 valid records per dataset by default, consistent with the Week 3 implementation.

## Running the Application

1. Start the Neo4j database instance.
2. Navigate to the Week 4 Neo4j directory.
3. Install the required Python dependency.
4. Run the Week 4 Python application.
5. Enter the Neo4j database password when prompted.
6. Select option 1 to import the GitHub Archive datasets.
7. Select an option from the application menu.

## Status

Implementation complete. Application testing and integration pending.