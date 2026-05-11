#!/bin/bash

# Chaos test script

set -e

echo "Starting chaos engineering tests..."

# Install chaos-mesh if not already installed
# helm repo add chaos-mesh https://charts.chaos-mesh.org
# helm install chaos-mesh chaos-mesh/chaos-mesh -n chaos-testing --create-namespace

echo "Applying chaos experiments..."

# Apply pod failure chaos
kubectl apply -f chaos/pod-failure.yaml

echo "Waiting 2 minutes for pod failure experiment..."
sleep 120

echo "Applying network delay chaos..."

# Apply network delay chaos
kubectl apply -f chaos/network-delay.yaml

echo "Waiting 3 minutes for network delay experiment..."
sleep 180

echo "Cleaning up chaos experiments..."

# Clean up
kubectl delete -f chaos/pod-failure.yaml --ignore-not-found=true
kubectl delete -f chaos/network-delay.yaml --ignore-not-found=true

echo "Chaos tests completed!"

# Check service status
echo "Service Status After Chaos:"
kubectl get pods -n microservices
