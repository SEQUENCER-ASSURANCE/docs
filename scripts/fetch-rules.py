#!/usr/bin/env python3
"""Download the approved FedRAMP rules and check them against fedramp-rules.lock.json.

Copied into each repo as scripts/fetch-rules.py by brain's update_rules.py. Change it there.
"""

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "rules_sha256": "fedramp-consolidated-rules.json",
    "schema_sha256": "schemas/fedramp-consolidated-rules.schema.json",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default="fedramp-rules", help="folder to write into")
    args = parser.parse_args()

    lock = json.loads((ROOT / "fedramp-rules.lock.json").read_text())
    downloads = {}
    for key, path in FILES.items():
        url = f'https://raw.githubusercontent.com/{lock["source"]}/{lock["commit"]}/{path}'
        with urllib.request.urlopen(url, timeout=60) as response:
            body = response.read()
        if hashlib.sha256(body).hexdigest() != lock[key]:
            sys.exit(f"{path} doesn't match fedramp-rules.lock.json. Nothing was written.")
        downloads[path] = body

    for path, body in downloads.items():
        target = Path(args.out) / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
    print(f'FedRAMP rules {lock["version"]} written to {args.out}')


if __name__ == "__main__":
    main()
