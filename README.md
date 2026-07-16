# 🏥 Hospital Management System

A simple Hospital Management System built using Flask, MySQL and Docker Compose.

## Features

- Add Patient
- View Patients
- Edit Patient
- Delete Patient

## Technologies Used

- Python
- Flask
- MySQL
- Docker
- Docker Compose

## Project Structure

```
hospital-management/
│
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── templates/
│   └── static/
│
├── database/
│   └── init.sql
│
├── docker-compose.yml
├── .env
├── README.md
└── .gitignore
```

## Run the Project

Build  and start:

```bash
docker compose up --build
```

Stop the project:

```bash
docker compose down
```

Open the application:

```
http://localhost:5000
```

## Author

Puspa
