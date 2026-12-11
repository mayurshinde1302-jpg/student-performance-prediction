# Student Management System

A beginner-friendly Java console application for managing student records.

## Features
- Add a student
- List all students
- Search by student ID
- Update a student's name and marks
- Delete a student
- Calculate a student's pass/fail status

## Requirements
- Java 17 or later

## Run
From this folder:

```bash
javac src/Main.java src/Student.java src/StudentManager.java
java -cp src Main
```

## Project structure
- `src/Student.java` — student data model
- `src/StudentManager.java` — record management operations
- `src/Main.java` — console menu and user interaction

This project stores records in memory; data resets when the application exits.
