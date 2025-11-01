# Kela Tech Assignment – URL Validation Test (Playwright + Pytest + Docker)

This project contains an automated test that launches a Chromium browser (headless mode), opens a URL, validates its content, and writes the result to an output file.  
It is fully containerized and can be executed using Docker without installing Python or Playwright locally.

### What the test does
1. Reads URL + expected text from `config.json`
2. Launches Chromium via Playwright
3. Opens the page
4. Verifies that the expected text appears in the current page URL
5. Writes the current page URL to output file

## Requirements

- Docker installed and running  
- No need to install Python, Playwright or browsers locally  
- Works on Windows (validated), macOS and Linux

## Project Structure
```
kela-tech-assignment/
├─ tests/                 <-- Test files folder
│  └─ test_url.py         <-- Main test case
├─ conftest.py            <-- Pytest fixtures (setup/teardown)
├─ config.json            <-- Test configuration (URL, expected text, etc.)
├─ requirements.txt       <-- Python dependencies
├─ Dockerfile             <-- Docker build instructions
└─ README.md              <-- Project documentation (this file)
```

## Configuration:
You can modify `config.json` to test with different parameters.
```
{
  "target_url": "https://www.google.com",
  "validation_string": "google",
  "output_file": "url.txt"
}
```

## Build the Docker image

```sh
docker build -t kela-assignment .
```

## Test execution (headless mode) - basic
```sh
docker run --rm kela-assignment
```

## Test execution - save to host machine’s file system
```sh
docker run --rm -e HEADLESS=1 -e OUTPUT_FILE=/results/url_1.txt -v "${PWD}:/results" kela-assignment
```
What this command does:
```
--rm                               <-- Remove container after test finishes
-e HEADLESS=1                      <-- Run browser in headless mode (no GUI)
-e OUTPUT_FILE=/results/url_1.txt  <-- Path inside container where output file will be written
-v "${PWD}:/results"               <-- Maps current host folder to /results inside container, so output file is saved locally
```
After execution, you will find the generated file in your current folder: `url_1.txt`

> **Note:** `HEADLESS=0` inside Docker will not open a visible browser window.  
> Docker containers do not have a graphical display.  
> Use `HEADLESS=0` **only when running locally outside Docker**.


## Directory mapping - output file to host folder
Full path:
```
-v "C:\Users\username\kela-tech-assignment:/results"
```

Current directory - PowerShell (Windows):
```
-v "${PWD}:/results"
```

Current directory - CMD (Windows):
```
-v "%cd%:/results"
```

Current directory - bash/sh (Linux/macOS/Git Bash):
```
-v "$(pwd):/results"
```

---

## Run tests locally (without Docker) – optional

Requires Python 3.10+ and Playwright installed.

If you want to run the tests directly on your machine:

``` sh
pip install -r requirements.txt
playwright install --with-deps chromium   # only required on first run
pytest -q -s
```

### Pytest CLI parameters:
```
-q <-- Quiet mode: Reduces Pytest output – only shows the final test result (pass/fail)
-s <-- Do not capture stdout/stderr: Allows print() or log output to appear in the console.
```

### Windows (PowerShell) - Run with visible browser (not headless):
``` sh
$env:HEADLESS="0"
pytest -q -s
```

### Windows CMD - Run with visible browser (not headless)
``` sh
set HEADLESS=0
pytest -q -s
```

### Linux / macOS - Run with visible browser (not headless)
``` sh
HEADLESS=0 pytest -q -s
```
