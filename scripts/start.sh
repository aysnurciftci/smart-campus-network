#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
sudo docker compose config -q
sudo docker compose up -d
sudo docker compose ps
