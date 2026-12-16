import argparse
import json
import sys
import time

import requests


def check(url):
    start = time.time()
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "uptime-checker/1.0 (learning project)"})
        ms = round((time.time() - start) * 1000)
        status = "DOWN" if r.status_code >= 400 else "UP"
        return {"url": url, "status": status, "code": r.status_code, "ms": ms}
    except requests.exceptions.RequestException as e:
        return {"url": url, "status": "DOWN", "code": None, "ms": None,
                "error": type(e).__name__}


def main():
    parser = argparse.ArgumentParser(description="Website uptime checker")
    parser.add_argument("--file", default="sites.txt", help="file with one URL per line")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args()

    try:
        with open(args.file) as f:
            urls = [line.strip() for line in f if line.strip()]
    except OSError as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        sys.exit(2)

    if not urls:
        print("Site list is empty", file=sys.stderr)
        sys.exit(2)

    results = [check(u) for u in urls]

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
