FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY check.py sites.txt ./

ENV TIMEOUT=5
ENV SITES_FILE=sites.txt
ENV RESULTS_FILE=results/history.json

CMD ["python", "check.py"]
