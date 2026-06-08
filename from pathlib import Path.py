from pathlib import Path

# Define the updated Python script content
script_content = '''#!/usr/bin/env python3
import os
import time
import random
import argparse
import csv
from rich.console import Console
from rich.progress import Progress
from duckduckgo_search import DDGS, DuckDuckGoSearchException

console = Console()

ASCII_LOGO = """
     \\n[bold yellow]  ___[/bold yellow][bold red]
 [bold yellow]__H__[/bold yellow]  [bold white]    Advanced Dorking Tool [/bold white]
 [bold yellow] [[/bold yellow][bold red],[/bold red][bold yellow]][/bold yellow]
 [bold yellow] [[/bold yellow][bold red])[/bold red][bold yellow]][/bold yellow]
 [bold yellow] [[/bold yellow][bold red];[/bold red][bold yellow]][/bold yellow][bold yellow]    DorkEye[/bold yellow]
 [bold yellow] |_|[/bold yellow]  [bold red]  ᵛ²ˑ⁴_ˣᴾˡᵒⁱᵗˢ³ᶜ [/bold red]
 [bold yellow]  V[/bold yellow]
    \\n[bold red]Legal disclaimer:[/bold red][bold yellow] attacking targets without prior mutual consent is illegal.[/bold yellow]
[bold red][!][/bold red][bold yellow] It is the end user's responsibility to obey all applicable local, state and federal laws.[/bold yellow]
"""

def print_logo():
    console.print(ASCII_LOGO, style="bold cyan")

def process_input(input_data):
    if os.path.isfile(input_data):
        with open(input_data, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    return [input_data]

def write_output(filename, results):
    with open(f"{filename}.csv", "a", newline='') as f:
        writer = csv.writer(f)
        for url in results:
            writer.writerow([url])

def fetch_ddg_results(query, count, retries=3):
    attempt = 0
    while attempt < retries:
        try:
            with DDGS() as ddgs:
                return list(ddgs.text(query, max_results=count))
        except DuckDuckGoSearchException as e:
            console.print(f"[red][!] Rate limit or error: {e}. Retrying in 180s...[/red]")
            time.sleep(180)
            attempt += 1
    console.print(f"[red][!] Failed after {retries} attempts.[/red]")
    return []

def begin_search(queries, count, output_file):
    all_results = []
    for index, query in enumerate(queries, start=1):
        console.print(f"\\n[bold green][*] Dorks:[/bold green] {query}")
        results = []

        with Progress() as progress:
            task = progress.add_task("[cyan][+] DuckDuckGo", total=count)
            search_results = fetch_ddg_results(query, count)
            for r in search_results:
                url = r.get("href") or r.get("url")
                if url:
                    results.append(url)
                    progress.advance(task)
                    if len(results) >= count:
                        break

        results = list(dict.fromkeys(results))
        console.print(f"[bold blue][+] Found {len(results)} results for this dork[/bold blue]")

        all_results.extend(results)
        if output_file:
            write_output(output_file, results)

        delay = round(random.uniform(30, 45), 2)
        console.print(f"[yellow][~] Waiting: {delay} seconds for the next dork...[/yellow]")
        time.sleep(delay)

        if index % 2 == 0:
            long_delay = round(random.uniform(120, 180), 2)
            console.print(f"[bold magenta][~] Waiting: {long_delay} seconds, bypass 403 Ratelimit[/bold magenta]")
            time.sleep(long_delay)

    return all_results

def main():
    parser = argparse.ArgumentParser(description="Dorking Tool with DuckDuckGo")
    parser.add_argument("-d", "--dork", required=True, help="Dork or file with dorks")
    parser.add_argument("-o", "--output", help="Output file name without extension")
    parser.add_argument("-c", "--count", type=int, default=10, help="Number of results per dork (default=10)")
    args = parser.parse_args()

    print_logo()
    start = time.time()
    queries = process_input(args.dork)
    begin_search(queries, args.count, args.output)
    end = time.time()

    console.print(f"\\n[bold yellow][*] Completed in {round(end - start, 2)} seconds[/bold yellow]")
    if args.output:
        console.print(f"[bold yellow][✓] Results saved to {args.output}.csv[/bold yellow]")

if __name__ == "__main__":
    main()
'''

# Write the script to a file
file_path = Path("dorkeye_updated.py")
file_path.write_text(script_content)

file_path.name
