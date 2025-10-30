Write-Host "🚀 Deploying App Health Monitoring System..." -ForegroundColor Green

# Build Docker images in Minikube
Write-Host "Building Docker images..." -ForegroundColor Yellow

# Правильное подключение к Minikube Docker daemon
& minikube -p minikube docker-env --shell powershell | Invoke-Expression

docker build -t app-health-fake-service:latest fake-service/
docker build -t app-health-dashboard:latest health-dashboard/

# Deploy to Kubernetes
Write-Host "Deploying to Kubernetes..." -ForegroundColor Yellow
kubectl apply -f manifests/namespace.yaml
kubectl apply -f manifests/fake-service-deployment.yaml
kubectl apply -f manifests/services.yaml
kubectl apply -f manifests/health-dashboard-deployment.yaml
kubectl apply -f manifests/monitoring/prometheus-config.yaml
kubectl apply -f manifests/monitoring/prometheus-deployment.yaml
kubectl apply -f manifests/monitoring/grafana-datasources.yaml
kubectl apply -f manifests/monitoring/grafana-deployment.yaml

# Wait for deployment with better error handling
Write-Host "Waiting for pods to be ready..." -ForegroundColor Yellow

# Даем больше времени и проверяем статус
Start-Sleep 30

# Проверяем статус подов
Write-Host "Checking pod status..." -ForegroundColor Yellow
kubectl get pods -n app-health

# Проверяем логи если поды не запускаются
Write-Host "Checking pod logs if any issues..." -ForegroundColor Yellow
kubectl logs -n app-health -l app=fake-service --tail=10

# Get service URLs
$minikube_ip = minikube ip
Write-Host "`n🎉 Deployment Complete!" -ForegroundColor Green
Write-Host "Health Dashboard: http://${minikube_ip}:30000" -ForegroundColor Cyan
Write-Host "Prometheus: http://${minikube_ip}:30001" -ForegroundColor Cyan
Write-Host "Grafana: http://${minikube_ip}:30002 (admin/admin123)" -ForegroundColor Cyan

# Open in browser
Start-Process "http://${minikube_ip}:30000"