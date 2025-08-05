# Concurrent Health Checker

A simple, fast, and modern tool for checking the status of multiple websites concurrently, with a live-updating dashboard directly in your terminal.

This project is built with Python, `asyncio`, `aiohttp`, and the beautiful `rich` library.

![Screenshot of the Health Checker in action](screenshot.png)  <!-- We'll add a screenshot later -->

## Features

- **Concurrent Checks:** Uses `asyncio` to check dozens of sites in parallel without waiting.
- **Live Dashboard:** A clean, flicker-free table that updates in real-time.
- **Detailed Status:** Shows HTTP status codes, reasons, response times, and connection errors.
- **Easy to Use:** Run it with a single command. Pass in your own list of URLs or use the default.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone  https://github.com/darshitp091/Health-Checker
    cd health_checker
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

**To run with the default list of websites:**

```bash
python checker.py
```

**To check your own list of websites:**

Simply add the URLs you want to check as arguments after the script name. This will ignore the default list.

```bash
python checker.py https://google.com https://your-site.dev http://localhost:8000
```

Press `Ctrl+C` to stop the checker.
