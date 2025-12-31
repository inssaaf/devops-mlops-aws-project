# Base image
FROM python:3.12

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY api/ api/
COPY model/ model/

# Expose port
EXPOSE 5000

# Run the app
CMD ["python", "api/app.py"]
