#!/bin/bash

# Development setup script

set -e

echo "Setting up microservices development environment..."

# Create .env file from example
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env from .env.example"
fi

# Make scripts executable
chmod +x scripts/*.sh

echo "Building Docker images..."
docker-compose build

echo "Starting services..."
docker-compose up -d

echo "Waiting for services to be ready..."
sleep 10

echo "Checking service health..."
curl http://localhost:5000/health || echo "Service A not ready yet"
curl http://localhost:8000/health || echo "Service B not ready yet"
curl http://localhost:3000/health || echo "Service C not ready yet"

echo ""
echo "Setup complete!"
echo ""
echo "Access services at:"
echo "  Service A (Usuarios): http://localhost:5000"
echo "  Service B (Pedidos):  http://localhost:8000"
echo "  Service C (Pagos):    http://localhost:3000"
echo "  Grafana:              http://localhost:3001 (admin/admin)"
echo "  Prometheus:           http://localhost:9090"
