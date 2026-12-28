import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

DEFAULT_TIMEOUT = 5.0


def get_timeout():
    raw = os.environ.get("TIMEOUT", str(DEFAULT_TIMEOUT))
    try:
        value = float(raw)
        if value <= 0:
            raise ValueError
        return value
    except ValueError:
        print(f"Invalid TIMEOUT '{raw}', using {DEFAULT_TIMEOUT}", file=sys.stderr)
        return DEFAULT_TIMEOUT


def check_site(url, timeout=DEFAULT_TIMEOUT):
    start = time.time()
    try:
        r = requests.get(url, timeout=timeout)
        ms = round((time.time() - start) * 1000)
        status = "DOWN" if r.status_code >= 400 else "UP"
        return {"url": url, "status": status, "code": r.status_code, "ms": ms}
    except requests.exceptions.RequestException as e:
        return {"url": url, "status": "DOWN", "code": None, "ms": None,
                "error": type(e).__name__}


def read_sites(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def load_history(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path) as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("history is not a list")
        return data
    except (OSError, ValueError) as e:
        print(f"Warning: cannot read {path} ({e}); starting a new history",
              file=sys.stderr)
        try:
            os.replace(path, path + ".corrupt")
        except OSError:
            pass
        return []


def save_history(path, results):
    history = load_history(path)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for r in results:
        history.append({"time": now, **r})
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w") as f:
            json.dump(history, f, indent=2)
        print(f"Saved {len(results)} results to {path} "
              f"({len(history)} entries total)", file=sys.stderr)
    except OSError as e:
        print(f"Warning: cannot write {path}: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="Website uptime checker")
    parser.add_argument("--file", default=os.environ.get("SITES_FILE", "sites.txt"),
                        help="file with one URL per line (env: SITES_FILE)")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args()

    results_file = os.environ.get("RESULTS_FILE", "results/history.json")
    timeout = get_timeout()

    try:
        urls = read_sites(args.file)
    except OSError as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        sys.exit(2)

    if not urls:
        print("Site list is empty", file=sys.stderr)
        sys.exit(2)

    results = [check_site(u, timeout) for u in urls]
    save_history(results_file, results)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"{'URL':<52} {'STATUS':<7} {'CODE':<6} TIME")
        print("-" * 78)
        for r in results:
            code = r["code"] if r["code"] else "-"
            ms = f"{r['ms']} ms" if r["ms"] is not None else "-"
            print(f"{r['url']:<52} {r['status']:<7} {str(code):<6} {ms}")

    sys.exit(1 if any(r["status"] == "DOWN" for r in results) else 0)


if __name__ == "__main__":
    main()
