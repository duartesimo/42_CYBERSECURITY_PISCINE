FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    iproute2 \
    iputils-ping \
    libpcap-dev \
    ftp \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY inquisitor .
RUN chmod +x inquisitor

COPY ftp_server.py .

ENV PATH="/app:${PATH}"

CMD ["/bin/bash"]
