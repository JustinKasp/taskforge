import typer
from rich.table import Table
from rich.console import Console
from taskforge.core import TaskManager

app = typer.Typer()
tm = TaskManager()
console = Console()

@app.command()
def add(title: str, desc: str = "", tags: str = ""):
    tm.add_task(title, desc, tags.split(",") if tags else [])
    console.print(f"[green]Task added:[/] {title}")

@app.command()
def list(tag: str = "", done: bool = False):
    tasks = tm.get_tasks(tag, done)
    table = Table(title="TaskForge: Tasks")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Done", justify="center")
    table.add_column("Tags")
    for t in tasks:
        table.add_row(str(t["id"]), t["title"], "✅" if t["done"] else "❌", ", ".join(t["tags"]))
    console.print(table)

@app.command()
def complete(id: int):
    if tm.complete_task(id):
        console.print(f"[blue]Marked complete:[/] #{id}")
    else:
        console.print(f"[red]Task not found:[/] #{id}")
