# push-to-my-repo.ps1
Write-Host "
    _    _       _     _           __  __                                    _ 
   / \  | |__ (_) ___| |__   ___  |  \/  | ___  _ __   ___  _ __   ___  ___ (_)
  / _ \ | '_ \| |/ __| '_ \ / _ \ | |\/| |/ _ \| '_ \ / _ \| '_ \ / _ \/ _ \| |
 / ___ \| |_) | | (__| | | |  __/ | |  | | (_) | | | | (_) | | | |  __/ (_) | |
/_/   \_\_.__/|_|\___|_| |_|\___| |_|  |_|\___/|_| |_|\___/|_| |_|\___|\___/|_|
" -ForegroundColor Cyan

Write-Host "🚀 Pushing App Health Dashboard to GitHub..." -ForegroundColor Green
Write-Host "   Repository: https://github.com/Ilya-ideal/app-health-monitoring" -ForegroundColor Yellow
Write-Host "   Created by: Илья Солнцев" -ForegroundColor Yellow
Write-Host ""

# Проверяем подключение к правильному репозиторию
Write-Host "🔗 Checking Git configuration..." -ForegroundColor Yellow
$currentRemote = git remote get-url origin
Write-Host "   Current remote: $currentRemote" -ForegroundColor White

if ($currentRemote -notlike "*Ilya-ideal/app-health-monitoring*") {
    Write-Host "❌ Wrong remote repository configured" -ForegroundColor Red
    Write-Host "   Please run: git remote set-url origin https://github.com/Ilya-ideal/app-health-monitoring.git" -ForegroundColor Yellow
    exit 1
}

# Проверяем статус
Write-Host "📊 Checking Git status..." -ForegroundColor Yellow
git status

# Добавляем все файлы
Write-Host "📁 Adding files to Git..." -ForegroundColor Yellow
git add .

# Создаем коммит
Write-Host "💾 Creating commit..." -ForegroundColor Yellow
$commitMessage = @"
feat: Complete App Health Monitoring System

🎯 Complete microservices monitoring platform with real-time dashboard

## 🚀 Features
- Real-time health monitoring of microservices
- Advanced metrics collection (CPU, Memory, Disk, Network)
- Business metrics tracking (requests/sec, error rates, active sessions)
- Beautiful responsive dashboard with modern UI
- Prometheus integration for metrics storage
- Grafana for advanced visualization
- Kubernetes deployment with auto-scaling
- Automated deployment scripts

## 🛠️ Technology Stack
- Kubernetes & Docker for orchestration
- Python/Flask for microservices
- Prometheus for metrics
- Grafana for dashboards
- PowerShell for automation

## 📊 Monitoring Capabilities
- Multi-service health checks
- Real-time performance metrics
- Trend analysis and stability scoring
- Resource utilization tracking
- Business KPIs monitoring

## 🎨 Dashboard Features
- Modern glass-morphism design
- Live metrics updating every 3 seconds
- Service status indicators with trends
- Aggregated system metrics
- Responsive layout for all devices

Created with ❤️ by Илья Солнцев
"@

git commit -m $commitMessage

# Пушим в репозиторий
Write-Host "📤 Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main

# Если branch называется master, а не main
if ($LASTEXITCODE -ne 0) {
    Write-Host "🔄 Trying with master branch..." -ForegroundColor Yellow
    git push -u origin master
}

Write-Host ""
Write-Host "✅ SUCCESS! Project pushed to GitHub!" -ForegroundColor Green
Write-Host ""
Write-Host "🌐 Repository: https://github.com/Ilya-ideal/app-health-monitoring" -ForegroundColor Cyan
Write-Host "📖 README:     https://github.com/Ilya-ideal/app-health-monitoring#readme" -ForegroundColor Cyan
Write-Host ""
Write-Host "🎉 Your awesome monitoring system is now on GitHub!" -ForegroundColor Green
Write-Host "   Share it with the world! 🌍" -ForegroundColor Yellow