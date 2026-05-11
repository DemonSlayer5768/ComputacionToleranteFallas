#!/bin/bash

# Logs script - view service logs

set -e

SERVICE=$1

if [ -z "$SERVICE" ]; then
    echo "Usage: ./scripts/logs.sh [service-a|service-b|service-c|all]"
    echo ""
    echo "Examples:"
    echo "  ./scripts/logs.sh service-a      # View Service A logs"
    echo "  ./scripts/logs.sh all            # View all service logs"
    exit 1
fi

if [ "$SERVICE" = "all" ]; then
    docker-compose logs -f
else
    docker-compose logs -f "$SERVICE"
fi
