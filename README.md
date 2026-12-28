# Uptime Checker

A small Python script that reads a list of websites and reports whether each is UP or DOWN, with its status code and response time in milliseconds.

## Install
```bash
pip install -r requirements.txt
```

## Run
```bash
python check.py            # table output
python check.py --json     # JSON output
```

Edit `sites.txt` to change which sites are checked (one URL per line).

## How it works
- A site is DOWN if the status code is 400 or higher, or if the request fails.
- Each request has a 5-second timeout, and one bad site does not stop the script.

## Exit codes
- `0`: all sites are up
- `1`: at least one site is down
- `2`: the site list is missing or empty

## Example output
![Output](output.jpeg)

## Docker

Build the image:
```bash
docker build -t uptimewatch .
```

Run it. Results are saved to `results/history.json` on your machine through a volume:
```powershell
docker run --rm -v "${PWD}/results:/app/results" uptimewatch
```

Run it with a different timeout, without rebuilding:
```powershell
docker run --rm -e TIMEOUT=2 -v "${PWD}/results:/app/results" uptimewatch
```

Use your own site list by mounting `sites.txt`:
```powershell
docker run --rm -v "${PWD}/results:/app/results" -v "${PWD}/sites.txt:/app/sites.txt" uptimewatch
```

## Configuration (environment variables)
| Variable | Default | Meaning |
|---|---|---|
| `TIMEOUT` | `5` | Request timeout in seconds |
| `SITES_FILE` | `sites.txt` | File with one URL per line |
| `RESULTS_FILE` | `results/history.json` | Where the history is saved |

## Results file
Every run appends new entries, so the history grows over time. A missing or corrupted file does not crash the script. Example:
```json
[
  {
    "time": "2026-12-18T17:26:00+00:00",
    "url": "https://github.com",
    "status": "UP",
    "code": 200,
    "ms": 1832
  },
  {
    "time": "2026-12-18T17:26:00+00:00",
    "url": "https://this-site-does-not-exist-12345.com",
    "status": "DOWN",
    "code": null,
    "ms": null,
    "error": "ConnectionError"
  }
]
```

## Example Docker run
![Docker run](docker-run.jpeg)

![Tests](https://github.com/halimasadia6/uptime-checker/actions/workflows/test.yml/badge.svg)
