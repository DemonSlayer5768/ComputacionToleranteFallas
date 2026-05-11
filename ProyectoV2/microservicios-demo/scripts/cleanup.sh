#!/bin/bash

# Cleanup script - remove all containers and volumes

set -e

echo "Cleaning up microservices..."

# Stop containers
docker-compose down

# Remove volumes
docker-compose down -v

echo "Cleanup complete!"
echo "Run './scripts/setup.sh' to start fresh"
