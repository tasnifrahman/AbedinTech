FROM python:3.11-slim

WORKDIR /app

# Copy the dependencies file and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application's code
COPY . .

# Command to run the application
# Use 0.0.0.0 to make it accessible from other containers
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]