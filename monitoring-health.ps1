# monitor-health.ps1
while ($true) {
    Clear-Host
    Write-Host "🔍 App Health Dashboard - Live Monitoring" -ForegroundColor Cyan
    Write-Host "   Created by Илья Солнцев | $(Get-Date)" -ForegroundColor Yellow
    Write-Host ""
    
    # Проверяем поды
    Write-Host "📊 Pod Status:" -ForegroundColor Green
    kubectl get pods -n app-health
    
    Write-Host ""
    Write-Host "🌐 Service Status:" -ForegroundColor Green
    try {
        $response = Invoke-WebRequest "http://localhost:30000/api/health-summary" -TimeoutSec 5
        $data = $response.Content | ConvertFrom-Json
        Write-Host "   Health Dashboard: ✅ ONLINE (Status: $($data.overall_status))" -ForegroundColor Green
    } catch {
        Write-Host "   Health Dashboard: ❌ OFFLINE" -ForegroundColor Red
    }
    
    try {
        $response = Invoke-WebRequest "http://localhost:30001/-/healthy" -TimeoutSec 5
        Write-Host "   Prometheus:       ✅ ONLINE" -ForegroundColor Green
    } catch {
        Write-Host "   Prometheus:       ❌ OFFLINE" -ForegroundColor Red
    }
    
    try {
        $response = Invoke-WebRequest "http://localhost:30002/api/health" -TimeoutSec 5
        Write-Host "   Grafana:          ✅ ONLINE" -ForegroundColor Green
    } catch {
        Write-Host "   Grafana:          ❌ OFFLINE" -ForegroundColor Red
    }
    
    Write-Host ""
    Write-Host "⏱️  Refreshing in 30 seconds... (Press Ctrl+C to stop)" -ForegroundColor Yellow
    Start-Sleep 30
}