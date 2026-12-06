####****************####
# Course: SDC435L - Advanced Databases
# Assignment: Week 4 Group Project - Neo4j Integration
# Date: Dec 6, 2026
# Provides an interactive menu for managing and analyzing
# GitHub Archive data stored in Neo4j.
####****************####

#### IMPORTS AND CONFIGURATION ####
import json  # Reads and processes JSON data.
import os  # Accesses environment variables.
from pathlib import Path  # Locates dataset files.
from getpass import getpass  # Prompts for the Neo4j database password.
from neo4j import GraphDatabase  # Connects to Neo4j.
from neo4j.exceptions import Neo4jError, DriverError  # Handles database errors.

# Establish the shared dataset location using the Week 3 structure.
DATA_FOLDER = (Path(__file__).resolve().parent.parent / "week1_redis" / "data")


#### DATABASE INITIALIZATION AND HELPER FUNCTIONS ####

# Execute Cypher queries and return results.
def query(driver, statement, **parameters):
    records, _, _ = driver.execute_query(statement, parameters_=parameters,
                                         database_=os.getenv('NEO4J_DATABASE', 'neo4j'))
    return [record.data() for record in records]


# Display query results.
def show(rows):
    if not rows:
        print('No results found.')
    for row in rows:
        print(' | '.join(f'{key}: {value}' for key, value in row.items()))


# Create uniqueness constraints to prevent duplicate node identifiers.
def initialize(driver):
    for label, prop in [('User', 'login'), ('Repository', 'name'),
                        ('Event', 'id'), ('Language', 'name')]:
        query(driver, f'CREATE CONSTRAINT IF NOT EXISTS FOR (n:{label}) REQUIRE n.{prop} IS UNIQUE')

#### DATASET IMPORT ####

# Import the shared GitHub datasets into Neo4j.
def import_archive(driver, limit=5000):

    # Import repository records.
    count = 0

    with open(DATA_FOLDER / "Sample_Repos.json", "r", encoding="utf-8") as source:
        for line in source:
            if count >= limit:
                break

            try:
                repository = json.loads(line)

                query(driver, '''
                    MERGE (r:Repository {name: $name})
                    SET r.watch_count = $watch_count
                ''', name=repository["repo_name"],
                     watch_count=int(repository.get("watch_count", 0)))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported {count} repositories.")

    # Import commits and establish contributor relationships.
    count = 0

    with open(DATA_FOLDER / "Sample_Commits.json", "r", encoding="utf-8") as source:
        for line in source:
            if count >= limit:
                break

            try:
                commit = json.loads(line)
                author = (commit.get("author") or {}).get("name", "")

                if not author or not commit["commit"] or not commit["repo_name"]:
                    continue

                query(driver, '''
                    MERGE (u:User {login: $author})
                    MERGE (r:Repository {name: $repo})
                    MERGE (e:Event {id: $commit_id})
                    SET e.type = 'Commit',
                        e.message = $message
                    MERGE (u)-[:CONTRIBUTED_TO]->(r)
                    MERGE (u)-[:PERFORMED]->(e)
                    MERGE (e)-[:ON_REPOSITORY]->(r)
                ''', author=author,
                     repo=commit["repo_name"],
                     commit_id=commit["commit"],
                     message=commit.get("message", ""))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported {count} commits.")

    # Import programming languages and repository relationships.
    count = 0

    with open(DATA_FOLDER / "Languages.json", "r", encoding="utf-8") as source:
        for line in source:
            if count >= limit:
                break

            try:
                repository = json.loads(line)

                for language in repository.get("language", []):

                    query(driver, '''
                        MERGE (r:Repository {name: $repo})
                        MERGE (l:Language {name: $language})
                        MERGE (r)-[rel:USES]->(l)
                        SET rel.bytes = $bytes
                    ''', repo=repository["repo_name"],
                         language=language["name"],
                         bytes=int(language.get("bytes", 0)))

                count += 1

            except (ValueError, KeyError, TypeError):
                continue

    print(f"Successfully imported language data from {count} repository records.")
    print("Data import completed successfully!")


#### USER INPUT VALIDATION ####
    
# Validate required user input.
def required(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError('A value is required.')
    return value


#### CREATE, READ, UPDATE, DELETE (CRUD) ####

### CREATE REPOSITORY
# Creates a repository, contributor and relationship between them.
def create_repository(driver):
    name = required('Repository (owner/name): ')
    login = required('Contributor name: ')
    description = input('Description: ')

    #### MERGE matches existing nodes or creates new nodes.
    # ON CREATE SET assigns the description to new repositories.
    # CONTRIBUTED_TO establishes the contributor relationship.
    show(query(driver, '''MERGE (r:Repository {name: $name})
        ON CREATE SET r.description = $description
        MERGE (u:User {login: $login})
        MERGE (u)-[:CONTRIBUTED_TO]->(r)
        RETURN r.name AS repository, u.login AS contributor''',
        name=name, login=login, description=description))


### READ REPOSITORY
# Retrieves repositories using a full or partial repository name.
def read_repository(driver):
    name = input('Repository name or partial name (blank lists up to 25): ').strip()

    ## MATCH retrieves repositories matching the search criteria.
    # OPTIONAL MATCH includes repositories without contributors or languages.
    # coalesce provides default values for missing properties.
    # collect(DISTINCT) groups results without duplicate values.
    show(query(driver, '''MATCH (r:Repository)
        WHERE toLower(r.name) CONTAINS toLower($name)
        OPTIONAL MATCH (u:User)-[:CONTRIBUTED_TO]->(r)
        OPTIONAL MATCH (r)-[:USES]->(l:Language)
        RETURN r.name AS repository,
               coalesce(r.description, '') AS description,
               coalesce(r.watch_count, 0) AS watch_count,
               collect(DISTINCT u.login) AS contributors,
               collect(DISTINCT l.name) AS languages
        ORDER BY repository LIMIT 25''', name=name))

### UPDATE REPOSITORY
# Updates the description of an existing repository.
def update_repository(driver):
    name = required('Exact repository name: ')
    description = input('New description: ')

    ## MATCH identifies the existing repository.
    # SET updates the description without changing the repository
    # identifier or its existing relationships.
    show(query(driver, '''MATCH (r:Repository {name: $name})
        SET r.description = $description
        RETURN r.name AS repository, r.description AS description''',
        name=name, description=description))


### DELETE REPOSITORY
# Removes a repository and its associated relationships.
# Preserves contributor and programming language nodes.
def delete_repository(driver):
    name = required('Exact repository name: ')

    ## Confirm deletion before removing repository data.
    if input(f'Delete {name} and its events? (y/n): ').strip().lower() != 'y':
        print('Cancelled.')
        return

    ## Identify the repository and its associated events.
    # Only delete events that are not shared with other repositories.
    # DETACH DELETE removes nodes and their connected relationships.
    show(query(driver, '''MATCH (r:Repository {name: $name})
        OPTIONAL MATCH (e:Event)-[:ON_REPOSITORY]->(r)
        WHERE NOT EXISTS {
            MATCH (e)-[:ON_REPOSITORY]->(other:Repository)
            WHERE other <> r
        }
        WITH r, collect(DISTINCT e) AS events
        FOREACH (e IN events | DETACH DELETE e)
        WITH r, r.name AS deleted_repository
        DETACH DELETE r
        RETURN deleted_repository''', name=name))


#### ADDITIONAL APPLICATION FEATURES ####


### FEATURE 1: CONTRIBUTOR COLLABORATION
# Identifies contributors who have contributed to the same repositories.
def collaborators(driver):
    login = required('Contributor name: ')

    ## Find contributors connected to the same repositories.
    # MATCH traverses the relationships between users and repositories.
    # WHERE excludes the selected contributor from the results.
    # count(DISTINCT) counts the number of shared repositories.
    # collect(DISTINCT) lists the shared repository names.
    # Results are sorted by shared repository count, highest first.
    show(query(driver, '''MATCH (u:User {login: $login})-[:CONTRIBUTED_TO]->(r:Repository)
        <-[:CONTRIBUTED_TO]-(other:User)
        WHERE other <> u
        RETURN other.login AS collaborator, count(DISTINCT r) AS shared_count,
               collect(DISTINCT r.name) AS shared_repositories
        ORDER BY shared_count DESC, collaborator LIMIT 20''', login=login))

### FEATURE 2: REPOSITORY SIMILARITIES
# Identifies repositories that share common contributors.
def similar_repositories(driver):
    name = required('Exact repository name: ')

    ## Find repositories connected through shared contributors.
    # MATCH traverses repository and contributor relationships.
    # WHERE excludes the selected repository from the results.
    # count(DISTINCT) counts the number of shared contributors.
    # collect(DISTINCT) lists the shared contributor names.
    # Results are sorted by shared contributor count, highest first.
    show(query(driver, '''MATCH (r:Repository {name: $name})<-[:CONTRIBUTED_TO]-(u:User)
        -[:CONTRIBUTED_TO]->(other:Repository)
        WHERE other <> r
        RETURN other.name AS similar_repository, count(DISTINCT u) AS shared_count,
               collect(DISTINCT u.login) AS shared_contributors
        ORDER BY shared_count DESC, similar_repository LIMIT 20''', name=name))


### FEATURE 3: MOST ACTIVE CONTRIBUTORS
# Identifies the top 10 contributors based on imported commit activity.
def active_contributors(driver):

    ## Find contributors and their associated commits and repositories.
    # MATCH traverses user, event and repository relationships.
    # WHERE limits the results to commit events.
    # count(DISTINCT) prevents duplicate commits and repositories from being counted.
    # Results are sorted by total commits, highest first.
    show(query(driver, '''MATCH (u:User)-[:PERFORMED]->(e:Event)-[:ON_REPOSITORY]->(r:Repository)
        WHERE e.type = 'Commit'
        RETURN u.login AS contributor, count(DISTINCT e) AS total_commits,
               count(DISTINCT r) AS repositories
        ORDER BY total_commits DESC, contributor LIMIT 10'''))


#### MAIN APPLICATION MENU ####

# Establishes the database connection and provides an interactive menu
# for importing, managing and analyzing GitHub data.
def main():

    ## Configure the Neo4j database connection.
    # Use environment variables when available or default connection values.
    # Prompt for the password if it is not already configured.
    uri = os.getenv('NEO4J_URI', 'bolt://localhost:7687')
    username = os.getenv('NEO4J_USER', 'neo4j')
    password = os.getenv('NEO4J_PASSWORD') or getpass('Neo4j password: ')

    ## Associate each menu option with its corresponding function.
    actions = {'1': import_archive, '2': create_repository, '3': read_repository,
               '4': update_repository, '5': delete_repository, '6': collaborators,
               '7': similar_repositories, '8': active_contributors}

    ## Connect to Neo4j and initialize the database constraints.
    try:
        with GraphDatabase.driver(uri, auth=(username, password)) as driver:
            driver.verify_connectivity()
            initialize(driver)

            ## Display the menu until the user selects Exit.
            while True:
                print('''\n--- GitHub Collaboration Tracker ---
                1. Import GitHub datasets
                2. Create repository/contributor
                3. Read repositories
                4. Update repository description
                5. Delete repository
                6. Find collaborators
                7. Find similar repositories
                8. Most active contributors
                0. Exit''')

                ## Collect and validate the user's menu selection.
                choice = input('Select an option: ').strip()

                if choice == '0':
                    break

                if choice not in actions:
                    print('Invalid option.')
                    continue

                ## Execute the selected function.
                # Handle operation errors without closing the application.
                try:
                    actions[choice](driver)
                except (Neo4jError, DriverError, OSError, ValueError) as error:
                    print(f'Operation failed: {error}')

    ## Handle database connection or initialization errors.
    except (Neo4jError, DriverError, OSError) as error:
        print(f'Connection or setup failed: {error}')


# Start the application when this Python file is executed directly.
if __name__ == '__main__':
    main()
