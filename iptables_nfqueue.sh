#!/bin/bash
# Warning: modifies iptables. Run with sudo.
set -e
if [ "$1" == "start" ]; then
  sudo iptables -I INPUT -j NFQUEUE --queue-num 1
  echo "Inserted NFQUEUE rule (INPUT)"
elif [ "$1" == "stop" ]; then
  sudo iptables -D INPUT -j NFQUEUE --queue-num 1 || true
  echo "Removed NFQUEUE rule (INPUT)"
else
  echo "Usage: $0 start|stop"
fi
