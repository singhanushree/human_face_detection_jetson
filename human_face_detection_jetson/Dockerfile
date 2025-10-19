FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy the requirements files
COPY requirements.txt requirements-jetson.txt ./

# Install dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    && pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir -r requirements-jetson.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy the application code
COPY app/ ./app/

# Expose the port for the Streamlit app
EXPOSE 8501

# Command to run the application
CMD ["streamlit", "run", "app/streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]