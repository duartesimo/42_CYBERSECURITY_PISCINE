#!/bin/bash

set -e

passwd onion

nginx
service ssh start
service tor start

ONION_ADDRESS=$(cat /var/lib/tor/hidden_service/hostname)

echo ""
echo "========================================"
echo "Onion Service"
echo "========================================"
echo "HTTP: http://$ONION_ADDRESS"
echo "SSH: torsocks ssh -p 4242 onion@$ONION_ADDRESS"
echo "========================================"
echo ""

exec bash
