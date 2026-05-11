#!/bin/bash

# Load testing script

set -e

echo "Starting load tests..."

# Check if Apache Bench is installed
if ! command -v ab &> /dev/null; then
    echo "Apache Bench not found. Installing..."
    # For Ubuntu/Debian
    sudo apt-get update
    sudo apt-get install -y apache2-utils
fi

# Service A load test
echo "Testing Service A (Usuarios)..."
ab -n 1000 -c 10 http://localhost:5000/usuarios

# Service B load test
echo "Testing Service B (Pedidos)..."
ab -n 1000 -c 10 http://localhost:8000/pedidos

# Service C load test
echo "Testing Service C (Pagos)..."
ab -n 1000 -c 10 http://localhost:3000/pagos

echo "Load tests completed!"
