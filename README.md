Enterprise Transaction Validation & Analytics API

A RESTful API simulating a backend payment gateway. This project demonstrates industry-standard backend engineering practices, including strict data validation, advanced SQL querying for fraud detection, and real-time data analytics.

🚀 Tech Stack

Framework: FastAPI

Data Validation: Pydantic

Database & ORM: SQLite + SQLAlchemy

Analytics: Pandas

Containerization: Docker

🌟 Key Features

The Ingestion Layer: Uses Pydantic to strictly enforce incoming JSON payload types (rejects invalid currencies, negative amounts).

The Fraud Detection Engine: Uses Advanced SQL Window Functions (PARTITION BY, RANGE BETWEEN) to calculate real-time transaction velocity and flag anomalous behavior.

The Analytics Engine: Exposes a Pandas-powered reporting endpoint to calculate total processing volume, average transaction size, and fraud rates grouped by currency.

🛠️ How to Run Locally

Clone the repository and navigate into it.

Create and activate a virtual environment:

python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate


Install dependencies:

pip install -r requirements.txt


Run the server:

uvicorn app.main:app --reload


Access the API: Go to http://127.0.0.1:8000/docs in your browser.

🐳 How to Run with Docker

Build the Docker Image:

docker build -t transaction-api .


Run the Docker Container:

docker run -p 8000:8000 transaction-api


Access the API: Go to http://127.0.0.1:8000/docs.

📡 Endpoints Overview

POST /api/v1/transactions/ - Submit a new transaction for validation and fraud checking.

GET /api/v1/transactions/{id} - Retrieve a specific transaction.

GET /api/v1/analytics/summary - Generate a real-time Pandas business report.