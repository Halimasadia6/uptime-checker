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
