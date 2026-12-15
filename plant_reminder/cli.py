"""Command-line interface."""
import argparse
import sys

from .models import Plant
from .scheduler import describe, due_tasks
from .storage import PlantStore


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="plant_reminder", description="Plant Care Reminder")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="add a new plant")
    a.add_argument("name")
    a.add_argument("--water", type=int, required=True, help="water every N days")
    a.add_argument("--fertilize", type=int, default=30, help="fertilize every N days")
    a.add_argument("--location", default="")

    sub.add_parser("list", help="list all plants")
    sub.add_parser("due", help="show plants that need care today")
    for cmd in ("water", "fertilize", "remove", "history"):
        sub.add_parser(cmd, help=f"{cmd} a plant").add_argument("name")
    return p


def main(argv=None, store: PlantStore = None) -> int:
    args = build_parser().parse_args(argv)
    store = store or PlantStore()
    try:
        if args.command == "add":
            store.add(Plant(args.name, args.water, args.fertilize, args.location))
            print(f"Added '{args.name}' (water every {args.water} days).")
        elif args.command == "list":
            plants = store.all()
            if not plants:
                print("No plants yet. Add one with: add <name> --water <days>")
            for pl in plants:
                print(f"- {pl.name:<20} {pl.location:<12} next water: {pl.next_watering()}"
                      f"   next fertilize: {pl.next_fertilizing()}")
        elif args.command == "due":
            tasks = due_tasks(store.all())
            if not tasks:
                print("All plants are happy. Nothing due today! 🌿")
            for name, task, days in tasks:
                print(f"[!] {task.capitalize():<10} {name:<20} {describe(days)}")
        elif args.command == "water":
            store.get(args.name).water(); store.save()
            print(f"Watered '{args.name}'.")
        elif args.command == "fertilize":
            store.get(args.name).fertilize(); store.save()
            print(f"Fertilized '{args.name}'.")
        elif args.command == "remove":
            store.remove(args.name)
            print(f"Removed '{args.name}'.")
        elif args.command == "history":
            hist = store.get(args.name).history
            if not hist:
                print("No care recorded yet.")
            for h in hist:
                print(f"{h['date']}  {h['action']}")
    except (KeyError, ValueError) as e:
        print(f"Error: {e.args[0]}", file=sys.stderr)
        return 1
    return 0
