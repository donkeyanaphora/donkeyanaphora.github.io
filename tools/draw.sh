#!/bin/sh
# Redraws every picture in the backyard, then its night copies.
# From the site folder: ./tools/draw.sh
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
python3 ground.py && python3 yard.py && python3 night.py && echo "Yard redrawn"
