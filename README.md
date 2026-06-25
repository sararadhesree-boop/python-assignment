# Python Assignment

## Overview

This repository contains two Python projects:

1. Task Management API (Task 1)
2. File Organizer Automation Tool (Task 2)

---

# Task 1 - Task Management API

## Description

A REST API built using FastAPI that allows users to manage tasks.

## Features

- Create Task
- View All Tasks
- View Single Task
- Update Task
- Delete Task
- SQLite Database Integration
- Input Validation
- Error Handling
- Automatic API Documentation

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

## Project Structure

```text
Task1_API

├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
│
├── requirements.txt
└── README.md
```

## How To Run

```bash
cd Task1_API

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

# Task 2 - File Organizer Automation Tool

## Description

A Python automation script that organizes files into folders based on file type.

## Features

- Automatic File Organization
- File Categorization
- Logging
- Error Handling
- Command Line Support

## Technologies Used

- Python
- os
- shutil
- json
- logging
- argparse

## Project Structure

```text
Task2_FileOrganizer

├── organizer.py
├── config.json
├── README.md
├── organizer.log
└── test_files
```

## How To Run

```bash
cd Task2_FileOrganizer

python organizer.py test_files
```

## Example

Before:

```text
photo.jpg
resume.pdf
movie.mp4
notes.txt
archive.zip
```

After:

```text
Images/
Documents/
Videos/
Archives/
```

---

# Git Workflow

## Git Commands Used

Initialize Repository

```bash
git init
```

Add Files

```bash
git add .
```

Commit Changes

```bash
git commit -m "Initial project setup"
```

Create Branch

```bash
git checkout -b feature-api-update
```

Merge Branch

```bash
git checkout main
git merge feature-api-update
```

Push To GitHub

```bash
git push -u origin main
```

---

# Screenshots

Include screenshots of:

- Task 1 API Running
- Swagger Documentation
- Task Creation Request
- Task List Response
- File Organizer Output
- Organized Folder Structure
- GitHub Repository
- Git Commit History

---

# Learning Outcomes

Through this project I learned:

- Python Programming
- FastAPI Development
- Database Integration
- REST API Development
- File Handling
- Automation Scripting
- Git Version Control
- GitHub Collaboration

---

# Author

Your Name

GitHub: https://github.com/sararadhesree-boop
