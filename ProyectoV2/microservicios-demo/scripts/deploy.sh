#!/bin/bash

# Deploy script for microservices

set -e

echo "Deploying microservices to Kubernetes..."

# Create namespace
kubectl apply -f k8s/namespace.yaml

# Apply configurations
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secrets.yaml

# Deploy services
kubectl apply -f k8s/service-a/
kubectl apply -f k8s/service-b/
kubectl apply -f k8s/service-c/

echo "Waiting for deployments to be ready..."

# Wait for rollout
kubectl rollout status deployment/service-a -n microservices
kubectl rollout status deployment/service-b -n microservices
kubectl rollout status deployment/service-c -n microservices

echo "All services deployed successfully!"

# Show status
echo "Service Status:"
kubectl get pods -n microservices
kubectl get services -n microservices
