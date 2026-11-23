# Week 2 - MongoDB Integration

## SDC435L - Advanced Databases

### GitHub Repository Data Analysis Application

This project uses Python and MongoDB to store, manage, and analyze GitHub repository data.

The application imports JSON-formatted GitHub repository information into MongoDB and allows users to perform CRUD operations and analyze repository statistics.

## Technologies Used

- Python 3
- MongoDB 7
- Docker Desktop
- PyMongo 4.20.1
- Visual Studio Code
- Git and GitHub

## Dependencies

Install the required Python package:

```bash
pip install -r requirements.txt
```

## Setup Instructions

1. Install Python, Docker Desktop, and Visual Studio Code.
2. Start Docker Desktop.
3. Create a MongoDB container if one does not already exist:

```bash
docker run -d --name mongodb -p 27017:27017 mongo:7
```

4. If the MongoDB container already exists but is stopped, start it:

```bash
docker start mongodb
```

5. Open the project in Visual Studio Code.
6. Install the Python dependencies using the requirements file.
7. Run the application from the project root:

```bash
python week2_mongodb/main.py
```

## Application Features

The application includes:

1. Import GitHub repository JSON data.
2. Create new GitHub repository records.
3. Read existing GitHub repository records.
4. Update repository watch counts.
5. Delete repository records.
6. Display stored GitHub repositories.
7. Display the 10 most watched repositories.
8. Display the 10 least watched repositories.
9. Display the 10 longest repository names.
10. Display the total repository count.

## Dataset

The application successfully imported 400,000 GitHub repository records into MongoDB.

Each repository contains:

- Repository name (`repo_name`)
- Watch count (`watch_count`)

## Testing

All four CRUD operations were successfully tested.

The three repository analysis features were also tested and produced results using the MongoDB dataset.

## Future Improvements

Future improvements may include additional repository statistics, data visualizations, and support for other database technologies.

## Course Information

Course: SDC435L - Advanced Databases

Project: Week 2 - MongoDB Integration
