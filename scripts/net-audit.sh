#!/usr/bin/env bash
set -euo pipefail

echo "=== DOCKER NETWORKS ==="
sudo docker network inspect kampus-repo_users kampus-repo_devices kampus-repo_backend \
  --format '{{.Name}} | internal={{.Internal}} | subnet={{range .IPAM.Config}}{{.Subnet}}{{end}}'

echo "=== IP ADDR & ROUTE (client1) ==="
sudo docker exec g05-client1 ip addr show eth0 || true
sudo docker exec g05-client1 ip route || true

echo "=== NEGATIVE TEST 1: client1 -> app1 (10.77.30.11:8080) ==="
if sudo docker exec g05-client1 nc -zw2 10.77.30.11 8080 2>/dev/null; then
  echo "FAIL: client1 reached app1"
else
  echo "PASS: client1 blocked from app1"
fi

echo "=== NEGATIVE TEST 2: sensor1 -> app1 (10.77.30.11:8080) ==="
if sudo docker exec g05-sensor1 nc -zw2 10.77.30.11 8080 2>/dev/null; then
  echo "FAIL: sensor1 reached app1"
else
  echo "PASS: sensor1 blocked from app1"
fi
