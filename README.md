
# UptimeWatch - Website Health Checker

A Python-based website monitoring tool that checks website availability, HTTP status codes, and response times. It supports Docker and stores check results in JSON history.

## Features

- Checks multiple websites.
- Displays UP or DOWN status.
- Shows HTTP status codes.
- Measures response time in milliseconds.
- Handles connection errors and timeouts.
- Saves every check in JSON history.
- Appends new results to existing history.
- Supports environment variables.
- Handles missing or corrupted history files.
- Runs inside a Docker container.

## Requirements

- Python 3
- Docker Desktop
- Requests library

## Installation

Install Python dependencies:

```bash
py -m pip install -r requirements.txt
```

## Run Locally

```bash
py check.py
```

## Docker Setup

Build the Docker image:

```bash
docker build -t uptimewatch .
```

Run the container:

```bash
docker run --rm -v "%cd%\results:/app/results" uptimewatch
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| TIMEOUT | 5 | Request timeout in seconds |
| SITES_FILE | sites.txt | Website list file |
| RESULTS_FILE | results/history.json | JSON history location |

Change timeout without rebuilding:

```bash
docker run --rm -e TIMEOUT=2 -v "%cd%\results:/app/results" uptimewatch
```

## JSON History

Every website check is stored in:

```text
results/history.json
```

The history contains:
- Timestamp
- Website URL
- Website status
- HTTP status code
- Response time

New results are appended to the existing history.

## Project Structure

```text
Website-Health-Checker/
│
├── check.py
├── sites.txt
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
└── results/
    └── history.json
```

## Author

Dhanesh waran

## Project

UptimeWatch - Python Website Health Checker with Docker
