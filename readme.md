AI Agent for Social Media Scheduling

This project is a lightweight, AI-powered agent for scheduling social media posts. It provides a FastAPI backend service that allows users to submit post content (text and an image), select target platforms, and set a specific time for publication. The system uses a background scheduler to automatically publish the posts.

This project is the backend solution for Challenge 1 of the Full Stack Web Developer Interview Challenge.

Technologies Used:

    Backend: FastAPI

    Database: SQLite

    Scheduling: APScheduler

    Containerization: Docker & Docker Compose

🚀 Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.
Prerequisites

You must have the following software installed on your machine:

    Git

    Docker

Installation & Setup

Follow these simple steps to get your development environment running.

1. Clone the Repository

First, clone the project repository to your local machine.

git clone <your-repository-url>

2. Navigate to the Project Directory

Change into the newly created project folder.

cd <your-project-folder>

3. Run the Application with Docker Compose

Use Docker Compose to build the application's Docker image and start the container. The --build flag is only necessary the first time you run it or after making changes to the Dockerfile or requirements.txt.

    docker-compose up --build

The application will start, and you will see the server logs in your terminal.
💻 Usage

Once the application is running, the API will be available on your local machine.

    API Base URL: http://localhost:8000

    Interactive API Documentation (Swagger UI): http://localhost:8000/docs

You can use the interactive documentation to test the API endpoints directly from your browser.
API Endpoints

    POST /posts/schedule/: Schedule a new post. Requires text, an image, target platforms, and a scheduled time.

    GET /posts/: Retrieve a list of all posts and their current status (scheduled, published, or failed).

📂 Project Structure

A brief overview of the key files in this project:

    /
    ├── .dockerignore       # Specifies files to exclude from the Docker image
    ├── Dockerfile          # Instructions to build the FastAPI application image
    ├── docker-compose.yml  # Defines and runs the multi-container Docker application
    ├── requirements.txt    # Lists the Python dependencies for the project
    ├── main.py             # The main FastAPI application file with API endpoints
    ├── database.py         # SQLAlchemy database setup and configuration
    ├── models.py           # Defines the database table schema
    ├── scheduler.py        # Logic for the background job that publishes posts
    └── uploads/            # Directory where uploaded images are stored
    
