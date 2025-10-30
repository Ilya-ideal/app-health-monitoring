# 🚀 App Health Monitoring System

![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

**Complete Microservices Monitoring Platform with Real-time Dashboard**

> Created by **[Илья Солнцев](https://github.com/Ilya-ideal)**

## 📖 Overview

A sophisticated microservices monitoring platform that provides real-time health monitoring, metrics collection, and beautiful visualization for distributed systems. This project demonstrates modern DevOps practices with full-stack monitoring capabilities.

![Dashboard Preview](docs/dashboard-preview.png)

## ✨ Features

### 🎯 Core Monitoring
- **Real-time Health Checks** - Continuous monitoring of service status
- **Advanced Metrics Collection** - CPU, Memory, Disk, Network, Response Times
- **Business Metrics** - Requests/sec, Error rates, Active sessions, Throughput
- **Trend Analysis** - Performance trends and stability scoring
- **Multi-dimensional Monitoring** - System, Business, and Quality metrics

### 🛠️ Technology Stack
- **Kubernetes** - Container orchestration and deployment
- **Docker** - Containerization of microservices
- **Prometheus** - Metrics collection and storage
- **Grafana** - Advanced visualization and dashboards
- **Python/Flask** - Microservices and dashboard backend
- **Minikube** - Local Kubernetes development

### 📊 Monitoring Capabilities
- ✅ Multi-service health monitoring
- ✅ Real-time metrics dashboard with modern UI
- ✅ Automated alerting and trend analysis
- ✅ Performance analytics and stability scoring
- ✅ Resource utilization tracking
- ✅ Business KPIs monitoring
- ✅ Load testing capabilities

## 🏗️ Architecture
┌─────────────────┐ ┌──────────────────┐ ┌─────────────────┐
│ Fake Service │ │ Health Dashboard │ │ Prometheus │
│ A & B │◄──►│ (Flask App) │◄──►│ (Monitoring) │
└─────────────────┘ └──────────────────┘ └─────────────────┘
│ │ │
│ │ │
└───────────────────────┼───────────────────────┘
│
▼
┌─────────────────┐
│ Grafana │
│ (Visualization)│
└─────────────────┘

## 🚀 Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- [Minikube](https://minikube.sigs.k8s.io/docs/start/)
- [kubectl](https://kubernetes.io/docs/tasks/tools/)

### 🎯 One-Command Deployment
```powershell
# Clone the repository
git clone https://github.com/Ilya-ideal/app-health-monitoring.git
cd app-health-monitoring

# Start everything with one command
.\start-project.ps1
The automated script will:

Start Minikube cluster

Build Docker images

Deploy to Kubernetes

Set up port forwarding

Open the dashboard in your browser

Manual Deployment

# Start Minikube
minikube start --memory=8192 --cpus=4

# Build Docker images
minikube docker-env
docker build -t app-health-fake-service:latest fake-service/
docker build -t app-health-dashboard:latest health-dashboard/

# Deploy to Kubernetes
kubectl apply -f manifests/

# Access the dashboard
kubectl port-forward -n app-health service/health-dashboard 30000:5001
📡 Access Points
After deployment, access the system at:

Service	URL	Credentials
Health Dashboard	http://localhost:30000	-
Prometheus	http://localhost:30001	-
Grafana	http://localhost:30002	admin/admin123
Fake Service A	http://localhost:5000	-
Fake Service B	http://localhost:5001	-
🔧 API Endpoints
Health Dashboard APIs
GET /api/health-summary - Overall system health status

GET /api/system-metrics - Aggregated system metrics

GET /api/trends - Performance trends analysis

GET /api/debug - Debug and system information

GET /api/service/{name} - Detailed service metrics

Fake Service APIs
GET /health - Service health check with detailed metrics

GET /metrics - Prometheus format metrics

GET /detailed-metrics - Extended business and system metrics

GET /stress/{duration} - Load testing endpoint

🗂️ Project Structure

app-health-monitoring/
├── fake-service/              # Mock microservices with metrics
│   ├── app.py                # Main service with monitoring endpoints
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile           # Container configuration
├── health-dashboard/         # Main monitoring dashboard
│   ├── app.py               # Flask dashboard application
│   ├── templates/           # HTML templates
│   │   └── index.html       # Main dashboard UI
│   ├── requirements.txt     # Python dependencies
│   └── Dockerfile           # Container configuration
├── manifests/               # Kubernetes configurations
│   ├── namespace.yaml       # Application namespace
│   ├── fake-service-deployment.yaml  # Microservices deployment
│   ├── health-dashboard-deployment.yaml  # Dashboard deployment
│   ├── services.yaml        # Kubernetes services
│   └── monitoring/          # Monitoring stack
│       ├── prometheus-config.yaml     # Prometheus configuration
│       ├── prometheus-deployment.yaml # Prometheus deployment
│       ├── grafana-datasources.yaml   # Grafana data sources
│       └── grafana-deployment.yaml    # Grafana deployment
├── k6-scripts/              # Load testing scripts
│   └── load-test.js         # k6 load testing configuration
├── docs/                    # Documentation
├── start-project.ps1        # Automated deployment script
├── stop-project.ps1         # Cleanup script
├── monitor-health.ps1       # Health monitoring script
├── push-to-my-repo.ps1      # GitHub deployment script
└── README.md               # This file
🎨 Features Showcase
Real-time Dashboard
Modern Glass-morphism Design - Beautiful UI with transparency effects

Live Metrics - Auto-updating every 3 seconds

Service Status Indicators - Color-coded health status

Trend Analysis - Performance trends with arrows

Stability Scoring - Service reliability metrics

Responsive Layout - Works on all device sizes

Advanced Monitoring
Multi-dimensional Metrics - System, Business, and Quality metrics

Business KPIs Tracking - Requests/sec, Error rates, Active users

Performance Analytics - Response times, Throughput, Utilization

Resource Monitoring - CPU, Memory, Disk, Network

Error Rate Monitoring - Failure rates and trends

🛠️ Management Scripts
Automated Scripts
start-project.ps1 - Complete system deployment

stop-project.ps1 - Clean shutdown of services

monitor-health.ps1 - Real-time health monitoring

push-to-my-repo.ps1 - GitHub deployment helper

Useful Commands
powershell
# View running pods
kubectl get pods -n app-health

# View service logs
kubectl logs -n app-health -l app=health-dashboard --tail=20

# Monitor system health
.\monitor-health.ps1

# Stop all services
.\stop-project.ps1
🤝 Contributing
Contributions are welcome! Here's how you can help:

Fork the repository

Create a feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

👨‍💻 Author
Илья Солнцев

GitHub: @Ilya-ideal

Project: App Health Monitoring

🙏 Acknowledgments
Kubernetes Community - Amazing container orchestration

Prometheus & Grafana Teams - Excellent monitoring tools

Flask Framework - Simple and powerful web framework

Docker Team - Revolutionizing containerization

⭐ If you find this project useful, please give it a star on GitHub!

<div align="center">
🚀 Ready to monitor your microservices? Start with .\start-project.ps1!
</div> ```