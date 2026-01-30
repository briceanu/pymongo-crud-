# PyMongo Async CRUD App

A **FastAPI** project demonstrating **asynchronous CRUD operations** with **MongoDB** using **PyMongo**, containerized with **Docker**.

This project shows how to build a modern Python backend with:

- **FastAPI** – high-performance Python web framework.
- **MongoDB** – NoSQL database for storing JSON-like documents.
- **PyMongo Async** – asynchronous integration with MongoDB.
- **Docker** – containerization for easy setup and deployment.

---

## Features

- Async CRUD operations (Create, Read, Update, Delete) on MongoDB collections.
- Transaction support across multiple collections.
- Fully containerized using Docker and Docker Compose.
- Pydantic models for request validation and response serialization.
- Ready for integration with frontend frameworks (React, Vue, etc.)

---

## Tech Stack

| Technology       | Purpose                              |
|-----------------|--------------------------------------|
| Python 3.13+     | Backend language                     |
| FastAPI          | Web framework                        |
| MongoDB          | Database                              |
| PyMongo (async)  | Async MongoDB driver                  |
| Pydantic         | Data validation & serialization       |
| Docker           | Containerization                     |
| Docker Compose   | Multi-container orchestration         |

---

## Prerequisites

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)
- Python 3.13+ (for local development)

---

## Setup & Running Locally

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/pymongo-crud-app.git
cd pymongo-crud-app

docker-compose up -d