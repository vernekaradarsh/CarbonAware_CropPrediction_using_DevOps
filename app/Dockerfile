# --- STAGE 1: BUILDER ---
FROM python:3.10-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential && rm -rf /var/lib/apt/lists/*

# CHANGE: Look inside the app subfolder for requirements
COPY ./app/requirements.txt . 
RUN pip install --user --no-cache-dir -r requirements.txt

# --- STAGE 2: RUNNER ---
FROM python:3.10-slim AS runner
WORKDIR /app

RUN mkdir -p /app/data /app/results

COPY --from=builder /root/.local /root/.local

# CHANGE: Specifically copy train.py from the app subfolder
COPY ./app/train.py /app/

ENV PATH=/root/.local/bin:$PATH
CMD ["python3", "train.py"]
