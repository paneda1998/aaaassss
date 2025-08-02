# Use the official Python image from the Docker Hub
FROM hub.hamdocker.ir/library/python:3.11.6-slim

# Install Node.js
RUN apt-get update && apt-get install -y curl gnupg && \
    curl -fsSL https://deb.nodesource.com/setup_16.x | bash - && \
    apt-get install -y nodejs

RUN curl -LJ https://get.helm.sh/helm-v3.8.2-linux-amd64.tar.gz -o helm.tar.gz && \
    tar xzf helm.tar.gz && mv linux-amd64/helm /usr/bin/helm && \
    rm -rf linux-amd64 helm.tar.gz

# Set the working directory in the container
WORKDIR /app

# Copy the dependencies file to the working directory
COPY requirements.txt .

# Install any dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the content of the local src directory to the working directory
COPY . .

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
