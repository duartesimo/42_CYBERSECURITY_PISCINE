FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY stockholm /app/stockholm

RUN chmod +x /app/stockholm

RUN useradd -m -s /bin/bash student

COPY stockholm_samples.zip /app/stockholm_samples.zip

USER student

WORKDIR /home/student

RUN mkdir infection

ENV PATH="/app:${PATH}"

CMD ["/bin/bash"]
