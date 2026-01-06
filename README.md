# Selenium Hello World - Docker Version

A Dockerized Selenium application that automates form filling on a web page.

## Prerequisites

- Docker
- Docker Compose

## Quick Start

### Using Docker Compose (Recommended)

1. Build and run the containers:
```bash
docker-compose up --build
```

2. The application will:
   - Start an nginx web server hosting the form at http://localhost:8080
   - Run the Selenium script to automatically fill and submit the form
   - Print the form results to the console

### Using Docker Only

1. Build the image:
```bash
docker build -t selenium-app .
```

2. Run a container:
```bash
docker run --rm selenium-app
```

Note: When using Docker only, you'll need to provide a web server URL via the `APP_URL` environment variable.

## Environment Variables

- `CHROMEDRIVER_PATH`: Path to ChromeDriver executable (default: `/usr/local/bin/chromedriver`)
- `APP_URL`: URL of the form to test (default: `http://web:80/index.html`)

## Development

To run with live code changes:
```bash
docker-compose up
```

The `app.py` file is mounted as a volume, so changes will be reflected on the next run.

## Architecture

- **web**: Nginx container serving the HTML form
- **selenium**: Python container running the Selenium automation script

## Files

- `Dockerfile`: Defines the Selenium container with Chrome and ChromeDriver
- `docker-compose.yml`: Orchestrates the web server and Selenium containers
- `app.py`: Selenium automation script
- `index.html`: HTML form with Tailwind CSS
- `requirements.txt`: Python dependencies

## Notes

- Chrome runs in headless mode inside the container
- The containers communicate via a Docker network
- The web server is accessible at http://localhost:8080 from your host machine
