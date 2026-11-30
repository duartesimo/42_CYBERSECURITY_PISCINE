FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y \
    nginx \
    tor \
    openssh-server \
    && rm -rf /var/lib/apt/lists/*

COPY index.html /var/www/html/index.html
COPY nginx.conf /etc/nginx/nginx.conf
COPY torrc /etc/tor/torrc
COPY sshd_config /etc/ssh/sshd_config

RUN useradd -m -s /bin/bash onion \
    && mkdir -p /run/sshd

COPY start.sh /start.sh
RUN chmod +x /start.sh

CMD ["/start.sh"]
