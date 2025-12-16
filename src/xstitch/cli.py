import argparse
import sys
from pathlib import Path

from .init import init_project


def main():
    parser = argparse.ArgumentParser(prog="xstitch")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init = subparsers.add_parser("init", help="Initialize project")
    init.add_argument(
        "--name",
        type=str,
        help="Project name (default: 'Night at the Races')"
    )
    init.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing project.json"
    )
    init.set_defaults(func=cmd_init)

    args = parser.parse_args()
    args.func(args)


def cmd_init(args):
    """Handle the init command."""
    data_dir = Path("data")
    
    try:
        result = init_project(data_dir, name=args.name, force=args.force)
        
        print(f"Data directory: {result['data_dir'].absolute()}")
        
        if result['project_created']:
            print("Created project.json")
        elif result['project_existed']:
            print("Project.json already exists (use --force to overwrite)")
        
        print("Initialization completed successfully.")
        
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)