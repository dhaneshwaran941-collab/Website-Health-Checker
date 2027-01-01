# UptimeWatch - Website Health Checker

[![UptimeWatch CI](https://github.com/dhaneshwaran941-collab/Website-Health-Checker/actions/workflows/test.yml/badge.svg)](https://github.com/dhaneshwaran941-collab/Website-Health-Checker/actions/workflows/test.yml)

A Python-based website monitoring tool that checks website availability, HTTP status codes, and response times. It supports Docker, automated testing, GitHub Actions CI, and scheduled monitoring.

## Features

- Checks multiple websites.
- Displays UP or DOWN status.
- Measures response time.
- Handles connection errors and timeouts.
- Saves monitoring results in JSON history.
- Supports environment variables.
- Runs inside Docker.
- Includes automated tests using pytest.
- Uses Ruff for Python code quality checks.
- GitHub Actions runs tests on every push and pull request.
- Scheduled website monitoring every 30 minutes.
- Automatically commits monitoring history to GitHub.

## Requirements

- Python 3
- Docker Desktop
- Requests
- Pytest
- Ruff

## Installation

```bash
git clone https://github.com/dhaneshwaran941-collab/Website-Health-Checker.git
cd Website-Health-Checker
pip install -r requirements.txt
pip install pytest ruff