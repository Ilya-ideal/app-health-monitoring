from flask import Flask, jsonify, render_template
import requests
import os
import time
import threading
from collections import deque
import json
from datetime import datetime

app = Flask(__name__)

# Конфигурация сервисов для мониторинга
SERVICES = os.environ.get('MONITORED_SERVICES', 'fake-service-a:5000,fake-service-b:5000').split(',')

# Расширенное хранилище для метрик
service_metrics = {}
health_history = {}
detailed_metrics_history = {}

# Очереди для хранения истории
for service in SERVICES:
    service_metrics[service] = {
        'cpu_history': deque(maxlen=100),
        'memory_history': deque(maxlen=100),
        'disk_history': deque(maxlen=100),
        'network_history': deque(maxlen=100),
        'response_time_history': deque(maxlen=100),
        'request_rate_history': deque(maxlen=100),
        'error_rate_history': deque(maxlen=100)
    }
    health_history[service] = deque(maxlen=50)
    detailed_metrics_history[service] = deque(maxlen=30)

def check_service_health():
    """Фоновая задача для проверки здоровья сервисов с расширенными метриками"""
    while True:
        for service in SERVICES:
            try:
                # Пробуем получить расширенные метрики
                detailed_url = f'http://{service}/detailed-metrics'
                start_time = time.time()
                
                response = requests.get(detailed_url, timeout=5)
                response_time = (time.time() - start_time) * 1000
                
                if response.status_code == 200:
                    data = response.json()
                    
                    # Сохраняем основные метрики
                    perf_metrics = data.get('performance_metrics', {})
                    biz_metrics = data.get('business_metrics', {})
                    quality_metrics = data.get('quality_metrics', {})
                    
                    timestamp = time.time()
                    
                    # Основные метрики
                    service_metrics[service]['cpu_history'].append({
                        'timestamp': timestamp,
                        'value': perf_metrics.get('cpu_load', 0)
                    })
                    service_metrics[service]['memory_history'].append({
                        'timestamp': timestamp,
                        'value': perf_metrics.get('memory_percent', 0)
                    })
                    service_metrics[service]['disk_history'].append({
                        'timestamp': timestamp,
                        'value': perf_metrics.get('disk_percent', 0)
                    })
                    service_metrics[service]['network_history'].append({
                        'timestamp': timestamp,
                        'value': perf_metrics.get('network_throughput_mbps', 0)
                    })
                    service_metrics[service]['response_time_history'].append({
                        'timestamp': timestamp,
                        'value': response_time
                    })
                    service_metrics[service]['request_rate_history'].append({
                        'timestamp': timestamp,
                        'value': biz_metrics.get('requests_per_second', 0)
                    })
                    service_metrics[service]['error_rate_history'].append({
                        'timestamp': timestamp,
                        'value': biz_metrics.get('error_rate', 0)
                    })
                    
                    # Сохраняем историю здоровья
                    health_history[service].append({
                        'timestamp': timestamp,
                        'status': 'healthy',  # Предполагаем healthy если ответ 200
                        'response_time': response_time
                    })
                    
                    # Сохраняем детальные метрики
                    detailed_metrics_history[service].append({
                        'timestamp': timestamp,
                        'performance': perf_metrics,
                        'business': biz_metrics,
                        'quality': quality_metrics,
                        'system_info': data.get('system_info', {})
                    })
                    
                else:
                    # Сервис недоступен
                    health_history[service].append({
                        'timestamp': time.time(),
                        'status': 'unhealthy',
                        'response_time': -1
                    })
                    
            except requests.exceptions.RequestException as e:
                # Сервис полностью недоступен
                print(f"Error checking {service}: {e}")
                health_history[service].append({
                    'timestamp': time.time(),
                    'status': 'unhealthy',
                    'response_time': -1
                })
        
        time.sleep(8)  # Проверяем каждые 8 секунд

# Запускаем фоновую задачу
monitor_thread = threading.Thread(target=check_service_health, daemon=True)
monitor_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/health-summary')
def health_summary():
    """API эндпоинт для получения сводки о здоровье сервисов"""
    try:
        summary = {
            'timestamp': time.time(),
            'services': [],
            'overall_status': 'healthy',
            'statistics': {
                'total_services': len(SERVICES),
                'healthy_count': 0,
                'degraded_count': 0,
                'unhealthy_count': 0
            },
            'system_metrics': {
                'total_cpu_usage': 0,
                'total_memory_usage': 0,
                'total_disk_usage': 0,
                'avg_response_time': 0,
                'total_requests_per_second': 0
            },
            'created_by': 'Илья Солнцев',
            'version': '2.0.0'
        }
        
        total_cpu = 0
        total_memory = 0
        total_disk = 0
        total_response_time = 0
        total_rps = 0
        service_count = 0
        
        for service in SERVICES:
            if health_history[service]:
                latest_health = health_history[service][-1]
                status = latest_health['status']
                
                # Подсчет статистики
                if status == 'healthy':
                    summary['statistics']['healthy_count'] += 1
                elif status == 'degraded':
                    summary['statistics']['degraded_count'] += 1
                    summary['overall_status'] = 'degraded'
                else:
                    summary['statistics']['unhealthy_count'] += 1
                    summary['overall_status'] = 'unhealthy'
                
                # Получаем последние метрики
                cpu_current = service_metrics[service]['cpu_history'][-1]['value'] if service_metrics[service]['cpu_history'] else 0
                memory_current = service_metrics[service]['memory_history'][-1]['value'] if service_metrics[service]['memory_history'] else 0
                disk_current = service_metrics[service]['disk_history'][-1]['value'] if service_metrics[service]['disk_history'] else 0
                network_current = service_metrics[service]['network_history'][-1]['value'] if service_metrics[service]['network_history'] else 0
                rps_current = service_metrics[service]['request_rate_history'][-1]['value'] if service_metrics[service]['request_rate_history'] else 0
                
                # Суммируем для общих метрик
                total_cpu += cpu_current
                total_memory += memory_current
                total_disk += disk_current
                total_response_time += latest_health['response_time'] if latest_health['response_time'] > 0 else 0
                total_rps += rps_current
                service_count += 1
                
                service_info = {
                    'name': service,
                    'status': status,
                    'last_checked': latest_health['timestamp'],
                    'response_time': latest_health['response_time'],
                    'current_metrics': {
                        'cpu_percent': cpu_current,
                        'memory_percent': memory_current,
                        'disk_percent': disk_current,
                        'network_mbps': network_current,
                        'requests_per_second': rps_current
                    },
                    'trends': {
                        'cpu_trend': get_trend(service_metrics[service]['cpu_history']),
                        'memory_trend': get_trend(service_metrics[service]['memory_history']),
                        'response_trend': get_trend(service_metrics[service]['response_time_history'])
                    }
                }
                summary['services'].append(service_info)
            else:
                # Нет данных о сервисе
                service_info = {
                    'name': service,
                    'status': 'unknown',
                    'last_checked': 0,
                    'response_time': -1,
                    'current_metrics': {
                        'cpu_percent': 0,
                        'memory_percent': 0,
                        'disk_percent': 0,
                        'network_mbps': 0,
                        'requests_per_second': 0
                    },
                    'trends': {
                        'cpu_trend': 'stable',
                        'memory_trend': 'stable',
                        'response_trend': 'stable'
                    }
                }
                summary['services'].append(service_info)
                summary['overall_status'] = 'degraded'
        
        # Рассчитываем общие метрики системы
        if service_count > 0:
            summary['system_metrics'] = {
                'total_cpu_usage': round(total_cpu / service_count, 1),
                'total_memory_usage': round(total_memory / service_count, 1),
                'total_disk_usage': round(total_disk / service_count, 1),
                'avg_response_time': round(total_response_time / service_count, 2),
                'total_requests_per_second': round(total_rps, 2)
            }
        
        return jsonify(summary)
    
    except Exception as e:
        print(f"Error in health-summary: {e}")
        return jsonify({'error': str(e), 'created_by': 'Илья Солнцев'}), 500

def get_trend(history, points=5):
    """Определяет тренд на основе последних точек данных"""
    if len(history) < points:
        return 'stable'
    
    recent = [item['value'] for item in list(history)[-points:]]
    if len(recent) < 2:
        return 'stable'
    
    first = recent[0]
    last = recent[-1]
    
    if last > first * 1.1:  # Увеличился на 10%
        return 'up'
    elif last < first * 0.9:  # Уменьшился на 10%
        return 'down'
    else:
        return 'stable'

@app.route('/api/service/<service_name>')
def service_details(service_name):
    """Детальная информация по конкретному сервису"""
    if service_name not in SERVICES:
        return jsonify({'error': 'Service not found', 'created_by': 'Илья Солнцев'}), 404
    
    return jsonify({
        'name': service_name,
        'created_by': 'Илья Солнцев',
        'metrics_history': {
            'cpu': list(service_metrics[service_name]['cpu_history']),
            'memory': list(service_metrics[service_name]['memory_history']),
            'disk': list(service_metrics[service_name]['disk_history']),
            'network': list(service_metrics[service_name]['network_history']),
            'response_time': list(service_metrics[service_name]['response_time_history'])
        },
        'health_history': list(health_history[service_name]),
        'detailed_metrics': list(detailed_metrics_history[service_name])
    })

@app.route('/api/system-metrics')
def system_metrics():
    """Метрики всей системы"""
    try:
        system_data = {
            'timestamp': time.time(),
            'created_by': 'Илья Солнцев',
            'total_services': len(SERVICES),
            'services_status': {},
            'aggregated_metrics': {
                'cpu': {'current': 0, 'max': 0, 'min': 100},
                'memory': {'current': 0, 'max': 0, 'min': 100},
                'disk': {'current': 0, 'max': 0, 'min': 100},
                'response_time': {'current': 0, 'max': 0, 'min': 1000}
            }
        }
        
        service_count = 0
        for service in SERVICES:
            if health_history[service]:
                latest_health = health_history[service][-1]
                
                # Основные метрики сервиса
                cpu = service_metrics[service]['cpu_history'][-1]['value'] if service_metrics[service]['cpu_history'] else 0
                memory = service_metrics[service]['memory_history'][-1]['value'] if service_metrics[service]['memory_history'] else 0
                disk = service_metrics[service]['disk_history'][-1]['value'] if service_metrics[service]['disk_history'] else 0
                response_time = latest_health['response_time'] if latest_health['response_time'] > 0 else 0
                
                system_data['services_status'][service] = {
                    'status': latest_health['status'],
                    'cpu': cpu,
                    'memory': memory,
                    'disk': disk,
                    'response_time': response_time
                }
                
                # Агрегируем метрики
                system_data['aggregated_metrics']['cpu']['current'] += cpu
                system_data['aggregated_metrics']['memory']['current'] += memory
                system_data['aggregated_metrics']['disk']['current'] += disk
                system_data['aggregated_metrics']['response_time']['current'] += response_time
                
                # Обновляем max/min
                system_data['aggregated_metrics']['cpu']['max'] = max(system_data['aggregated_metrics']['cpu']['max'], cpu)
                system_data['aggregated_metrics']['cpu']['min'] = min(system_data['aggregated_metrics']['cpu']['min'], cpu)
                
                system_data['aggregated_metrics']['memory']['max'] = max(system_data['aggregated_metrics']['memory']['max'], memory)
                system_data['aggregated_metrics']['memory']['min'] = min(system_data['aggregated_metrics']['memory']['min'], memory)
                
                service_count += 1
        
        # Рассчитываем средние значения
        if service_count > 0:
            for metric in ['cpu', 'memory', 'disk', 'response_time']:
                system_data['aggregated_metrics'][metric]['current'] = round(
                    system_data['aggregated_metrics'][metric]['current'] / service_count, 2
                )
        
        return jsonify(system_data)
    
    except Exception as e:
        return jsonify({'error': str(e), 'created_by': 'Илья Солнцев'}), 500

@app.route('/api/trends')
def trends():
    """Тренды метрик за время"""
    trends_data = {
        'timestamp': time.time(),
        'created_by': 'Илья Солнцев',
        'services': {}
    }
    
    for service in SERVICES:
        trends_data['services'][service] = {
            'cpu_trend': get_trend(service_metrics[service]['cpu_history']),
            'memory_trend': get_trend(service_metrics[service]['memory_history']),
            'response_trend': get_trend(service_metrics[service]['response_time_history']),
            'stability_score': calculate_stability_score(service)
        }
    
    return jsonify(trends_data)

def calculate_stability_score(service):
    """Рассчитывает оценку стабильности сервиса"""
    if not health_history[service]:
        return 0
    
    # Анализируем последние 20 проверок
    recent_checks = list(health_history[service])[-20:]
    healthy_count = sum(1 for check in recent_checks if check['status'] == 'healthy')
    
    return round((healthy_count / len(recent_checks)) * 100, 1) if recent_checks else 0

@app.route('/api/debug')
def debug():
    """Расширенная отладочная информация"""
    debug_info = {
        'services_config': SERVICES,
        'monitoring_active': True,
        'created_by': 'Илья Солнцев',
        'version': '2.0.0',
        'timestamp': time.time(),
        'health_history_sizes': {s: len(health_history[s]) for s in SERVICES},
        'metrics_history_sizes': {
            s: {
                'cpu': len(service_metrics[s]['cpu_history']),
                'memory': len(service_metrics[s]['memory_history']),
                'disk': len(service_metrics[s]['disk_history']),
                'network': len(service_metrics[s]['network_history'])
            } for s in SERVICES
        }
    }
    return jsonify(debug_info)

if __name__ == '__main__':
    print(f"🚀 Starting Advanced Health Dashboard v2.0 (Created by Илья Солнцев)")
    print(f"Monitoring services: {SERVICES}")
    app.run(host='0.0.0.0', port=5001, debug=False)