import json

from .project import PROJECT


def main() -> None:
    print(json.dumps(PROJECT, ensure_ascii=False, indent=2))
