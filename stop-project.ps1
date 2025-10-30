# stop-project.ps1
Write-Host "🛑 Stopping App Health Dashboard..." -ForegroundColor Yellow

# Останавливаем port-forward
Write-Host "🔌 Stopping port forwarding..." -ForegroundColor Yellow
Get-Job | Stop-Job
Get-Job | Remove-Job

# Останавливаем deployment (опционально)
$choice = Read-Host "Do you want to stop Kubernetes deployment? (y/n)"
if ($choice -eq 'y' -or $choice -eq 'Y') {
    Write-Host "☸️  Stopping Kubernetes deployment..." -ForegroundColor Yellow
    kubectl delete -f manifests/ -n app-health --ignore-not-found=true
}

Write-Host "✅ All services stopped" -ForegroundColor Green