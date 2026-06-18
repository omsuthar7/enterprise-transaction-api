# Use an official, lightweight Python image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /code

# Copy the requirements file into the container
COPY ./requirements.txt /code/requirements.txt

# Install the Python dependencies
# --no-cache-dir keeps the Docker image small by not saving downloaded install files
RUN pip install --no-cache-dir -r /code/requirements.txt

# Copy our entire 'app' directory into the container
COPY ./app /code/app

# Expose port 8000 so the outside world can talk to the container
EXPOSE 8000

# Command to run the FastAPI server when the container starts
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]