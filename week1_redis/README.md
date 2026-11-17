# SDC435L – Advanced Databases
## Week 1: Redis Integration

### Project Overview
This project uses Python and Redis to store, manage, and analyze GitHub Archive data. Redis runs inside a Docker container, and the application provides a command-line menu for database operations and data analysis.

### Technologies Used
- Python
- Redis
- Docker Desktop
- Visual Studio Code
- GitHub Archive JSON Dataset

### Application Features
1. Import GitHub Archive JSON data.
2. Create GitHub events.
3. View stored GitHub events.
4. Update existing GitHub events.
5. Delete GitHub events.
6. Analyze GitHub event types.
7. Identify the most active GitHub authors.
8. Identify the most active GitHub repositories.
9. Display the total number of stored records.

### Project Files
- `main.py` – Main application and menu.
- `database.py` – Redis connection and database functions.
- `crud.py` – Create, read, update, and delete operations.
- `features.py` – GitHub data analysis functions.
- `requirements.txt` – Python dependencies.

### Installation

Start Redis using Docker:

```bash
docker run -d --name github-redis -p 127.0.0.1:6379:6379 redis:7
```

If the container already exists, start it using:

```bash
docker start github-redis
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

### Testing Results

The application successfully imported and analyzed 25,000 GitHub commit records.

Testing confirmed that the Redis connection, CRUD operations, JSON import, and data analysis features function correctly.

### Course Information
**Course:** SDC435L – Advanced Databases  
**Assignment:** Week 1 – Redis Integration  
**Students:** Steven McGraw, Arnetta Jones, Lacey Roof, Christopher Lyles