# Base image: lightweight Python
FROM python:3.12-slim

# Working directory inside the container
WORKDIR /app

# Copy the application code into the image
COPY app.py .

# Command that runs when the container starts
CMD ["python", "app.py"]
