from rich.console import Console
from rich.panel import Panel

console = Console()

def display_results(results):
    for r in results:
        console.print(
            Panel(
                r["review"],
                title=f"Rank {r['rank']}",
                border_style="cyan"
            )
        )
