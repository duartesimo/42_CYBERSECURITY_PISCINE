#!/bin/bash

set -e

passwd onion

nginx
service ssh start
service tor start

echo ""
echo "Onion Service:"
cat /var/lib/tor/hidden_service/hostname

exec bash
