# Use a lightweight Python 3.10 base image
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Install system-level dependencies needed for audio processing
RUN apt-get update && \
    apt-get install -y ffmpeg libsndfile1 && \
    # Clean up apt caches to reduce image size
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy the entire project into the container
COPY . .

# Upgrade pip and install Python dependencies from requirements.txt
RUN pip install --upgrade pip setuptools wheel
RUN pip install -r requirements.txt

# Expose the port the FastAPI app will run on
EXPOSE 7860

# Default command to run the API via Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]