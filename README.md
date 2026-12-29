
# Website Health Checker

A beginner-friendly Python project that checks website availability and response time.

## Features

- Checks multiple websites.
- Displays UP or DOWN status.
- Shows HTTP status codes.
- Measures response time in milliseconds.
- Handles connection errors and timeouts.
- Returns exit code 1 if any website is down.

## Requirements

- Python 3
- Requests library

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script:

```bash
python check.py
```

## Configuration

Add or remove website URLs in `sites.txt`.
Each URL should be on a separate line.

## Exit Codes

- 0: All websites are UP.
- 1: One or more websites are DOWN.

## Technologies Used

- Python
- Requests
- Git
- GitHub
## Output Screenshot

![Website Health Checker Output](website-checker-output.png)
