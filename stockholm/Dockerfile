FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd -m -s /bin/bash student

USER student

WORKDIR /home/student

RUN mkdir infection

CMD ["/bin/bash"]
