import asyncio
import aiohttp
import time
from rich.live import Live
from rich.table import Table
from rich.console import Console

import argparse

def get_urls():
    """Parse command-line arguments to get a list of URLs."""
    parser = argparse.ArgumentParser(
        description="A concurrent website health checker with a live terminal dashboard."
    )
    parser.add_argument(
        "urls",
        nargs="*",
        default=[
            "https://google.com",
            "https://github.com",
            "https://www.python.org",
            "https://facebook.com",
            "https://microsoft.com",
            "https://apple.com",
            "https://amazon.com",
            "https://httpbin.org/status/404", # This will give a 404
            "https://a-non-existent-site-12345.com",  # This will fail to connect
        ],
        help="A list of URLs to check. If not provided, a default list will be used.",
    )
    args = parser.parse_args()
    return args.urls

# Get the target URLs from command-line arguments or use the default list
TARGET_URLS = get_urls()

console = Console()

# Dictionary to store the status of each URL
results = {url: {"status_code": "N/A", "reason": "Pending...", "response_time": "N/A", "error": None} for url in TARGET_URLS}

def generate_table() -> Table:
    """Generate the rich Table object from the current results."""
    table = Table(title="Website Health Check Status")
    table.add_column("URL", justify="left", style="cyan", no_wrap=True)
    table.add_column("Status", justify="center", style="magenta")
    table.add_column("Details", justify="left", style="green")
    table.add_column("Response Time", justify="right", style="yellow")

    for url, result in results.items():
        status_emoji = ""
        status_text = ""
        details = result['reason']
        response_time = result['response_time']

        if result['error']:
            status_emoji = "[bold red]❌ FAIL[/bold red]"
            status_text = "Error"
            details = str(result['error'])
            response_time = "-"
        elif result['status_code'] == 200:
            status_emoji = "[bold green]✅ OK[/bold green]"
            status_text = f"{result['status_code']}"
        elif result['status_code'] == "N/A":
            status_emoji = "[bold yellow]⏳ PENDING[/bold yellow]"
            status_text = "Pending"
        else:
            status_emoji = "[bold yellow]⚠️ WARN[/bold yellow]"
            status_text = f"{result['status_code']}"

        table.add_row(url, f"{status_emoji} {status_text}", details, response_time)
    return table

async def check_url(session, url):
    """Asynchronously checks a single URL and updates the results dict."""
    try:
        start_time = time.time()
        async with session.get(url, timeout=10) as response:
            response_time = time.time() - start_time
            results[url] = {
                "status_code": response.status,
                "reason": response.reason,
                "response_time": f"{response_time:.2f}s",
                "error": None
            }
    except Exception as e:
        results[url] = {
            "status_code": None,
            "reason": None,
            "response_time": None,
            "error": e
        }

async def main():
    """Main function to perform concurrent health checks and display results."""
    async with aiohttp.ClientSession() as session:
        with Live(generate_table(), screen=True, redirect_stderr=False) as live:
            while True:
                tasks = [check_url(session, url) for url in TARGET_URLS]
                await asyncio.gather(*tasks)
                live.update(generate_table())
                await asyncio.sleep(5) # Wait 5 seconds before checking again

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        console.print("\n[bold blue]Checker stopped by user.[/bold blue]")