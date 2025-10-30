pipeline {
    agent any
    
    environment {
        REGISTRY = "app-health"
        KUBECONFIG = credentials('kubeconfig')
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Unit Tests') {
            steps {
                script {
                    echo 'Running unit tests...'
                    // Здесь могут быть тесты для Python сервисов
                    sh 'python --version'
                }
            }
        }
        
        stage('Build Docker Images') {
            steps {
                script {
                    sh '''
                        eval $(minikube docker-env)
                        docker build -t ${REGISTRY}-fake-service:latest fake-service/
                        docker build -t ${REGISTRY}-dashboard:latest health-dashboard/
                    '''
                }
            }
        }
        
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    sh '''
                        kubectl apply -f manifests/namespace.yaml
                        kubectl apply -f manifests/fake-service-deployment.yaml
                        kubectl apply -f manifests/services.yaml
                        kubectl apply -f manifests/health-dashboard-deployment.yaml
                        kubectl apply -f manifests/monitoring/prometheus-config.yaml
                        kubectl apply -f manifests/monitoring/prometheus-deployment.yaml
                        kubectl apply -f manifests/monitoring/grafana-datasources.yaml
                        kubectl apply -f manifests/monitoring/grafana-deployment.yaml
                    '''
                }
            }
        }
        
        stage('Smoke Tests') {
            steps {
                script {
                    sh '''
                        kubectl rollout status deployment/health-dashboard -n app-health --timeout=300s
                        MINIKUBE_IP=$(minikube ip)
                        curl -f http://${MINIKUBE_IP}:30000/api/health-summary
                    '''
                }
            }
        }
        
        stage('Integration Tests') {
            steps {
                script {
                    echo 'Running integration tests...'
                    sh '''
                        kubectl exec -n app-health -it deployment/fake-service-a -- curl http://fake-service-b:5000/health
                    '''
                }
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline completed'
        }
        failure {
            sh '''
                kubectl rollout undo deployment/fake-service-a -n app-health
                kubectl rollout undo deployment/fake-service-b -n app-health  
                kubectl rollout undo deployment/health-dashboard -n app-health
            '''
            emailext (
                subject: "FAILED: Job '${env.JOB_NAME} [${env.BUILD_NUMBER}]'",
                body: "Проверьте сборку: ${env.BUILD_URL}",
                to: "developer@company.com"
            )
        }
        success {
            emailext (
                subject: "SUCCESS: Job '${env.JOB_NAME} [${env.BUILD_NUMBER}]'",
                body: "Сборка успешно завершена: ${env.BUILD_URL}",
                to: "developer@company.com"
            )
        }
    }
}