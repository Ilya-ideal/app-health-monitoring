# start-project.ps1
Write-Host "
██████╗ ██████╗  ██████╗ ██████╗ ███████╗ ██████╗ █████╗ ████████╗███████╗
██╔══██╗██╔══██╗██╔═══██╗██╔══██╗██╔════╝██╔════╝██╔══██╗╚══██╔══╝██╔════╝
██████╔╝██████╔╝██║   ██║██████╔╝█████╗  ██║     ███████║   ██║   █████╗  
██╔═══╝ ██╔══██╗██║   ██║██╔═══╝ ██╔══╝  ██║     ██╔══██║   ██║   ██╔══╝  
██║     ██║  ██║╚██████╔╝██║     ███████╗╚██████╗██║  ██║   ██║   ███████╗
╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚══════╝ ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝
" -ForegroundColor Cyan

Write-Host "🚀 App Health Dashboard - Complete Microservices Monitoring System" -ForegroundColor Green
Write-Host "   Created by Илья Солнцев" -ForegroundColor Yellow
Write-Host ""

# Проверяем зависимости
Write-Host "🔍 Checking dependencies..." -ForegroundColor Yellow
try {
    $minikubeStatus = minikube status --output json | ConvertFrom-Json
    if ($minikubeStatus.Host -ne "Running") {
        Write-Host "Starting Minikube..." -ForegroundColor Yellow
        minikube start --memory=8192 --cpus=4 --disk-size=40g
    }
} catch {
    Write-Host "❌ Minikube not found. Please install Minikube first." -ForegroundColor Red
    exit 1
}

# Подключаемся к Minikube Docker
Write-Host "🐳 Setting up Minikube environment..." -ForegroundColor Yellow
& minikube -p minikube docker-env --shell powershell | Invoke-Expression

# Собираем образы
Write-Host "🔨 Building Docker images..." -ForegroundColor Yellow
docker build -t app-health-fake-service:latest fake-service/
docker build -t app-health-dashboard:latest health-dashboard/

# Деплоим в Kubernetes
Write-Host "☸️  Deploying to Kubernetes..." -ForegroundColor Yellow
kubectl apply -f manifests/namespace.yaml
kubectl apply -f manifests/fake-service-deployment.yaml
kubectl apply -f manifests/services.yaml
kubectl apply -f manifests/health-dashboard-deployment.yaml
kubectl apply -f manifests/monitoring/prometheus-config.yaml
kubectl apply -f manifests/monitoring/prometheus-deployment.yaml
kubectl apply -f manifests/monitoring/grafana-datasources.yaml
kubectl apply -f manifests/monitoring/grafana-deployment.yaml

# Ждем запуска
Write-Host "⏳ Waiting for services to start..." -ForegroundColor Yellow
Start-Sleep 30

# Проверяем статус
Write-Host "📊 Checking deployment status..." -ForegroundColor Yellow
kubectl get pods -n app-health

# Запускаем port-forward в фоне
Write-Host "🔗 Setting up port forwarding..." -ForegroundColor Yellow
Get-Job | Where-Object {$_.Command -like "*port-forward*"} | Stop-Job

Start-Job -Name "health-dashboard-port" -ScriptBlock {
    kubectl port-forward -n app-health service/health-dashboard 30000:5001 --address='0.0.0.0'
}

Start-Job -Name "prometheus-port" -ScriptBlock {
    kubectl port-forward -n app-health service/prometheus 30001:9090 --address='0.0.0.0'
}

Start-Job -Name "grafana-port" -ScriptBlock {
    kubectl port-forward -n app-health service/grafana 30002:3000 --address='0.0.0.0'
}

Start-Sleep 10

# Показываем информацию о доступе
$minikube_ip = minikube ip
Write-Host ""
Write-Host "🎉 DEPLOYMENT COMPLETE!" -ForegroundColor Green
Write-Host ""
Write-Host "🌐 ACCESS URLs:" -ForegroundColor Cyan
Write-Host "   Health Dashboard: http://localhost:30000" -ForegroundColor White
Write-Host "   Prometheus:       http://localhost:30001" -ForegroundColor White
Write-Host "   Grafana:          http://localhost:30002 (admin/admin123)" -ForegroundColor White
Write-Host ""
Write-Host "🔧 SERVICE ENDPOINTS:" -ForegroundColor Cyan
Write-Host "   Fake Service A:   http://localhost:5000" -ForegroundColor White
Write-Host "   Fake Service B:   http://localhost:5001" -ForegroundColor White
Write-Host ""
Write-Host "📈 ADDITIONAL APIS:" -ForegroundColor Cyan
Write-Host "   System Metrics:   http://localhost:30000/api/system-metrics" -ForegroundColor White
Write-Host "   Trends:           http://localhost:30000/api/trends" -ForegroundColor White
Write-Host "   Debug:            http://localhost:30000/api/debug" -ForegroundColor White
Write-Host ""
Write-Host "🛠️  MANAGEMENT COMMANDS:" -ForegroundColor Cyan
Write-Host "   Stop services:    .\stop-project.ps1" -ForegroundColor White
Write-Host "   View logs:        kubectl logs -n app-health -l app=health-dashboard --tail=20" -ForegroundColor White
Write-Host "   View pods:        kubectl get pods -n app-health" -ForegroundColor White
Write-Host ""

# Открываем дашборд
Write-Host "🖥️  Opening Health Dashboard..." -ForegroundColor Yellow
Start-Process "http://localhost:30000"

Write-Host ""
Write-Host "✨ System is running! Created by Илья Солнцев" -ForegroundColor Green