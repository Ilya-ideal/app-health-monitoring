from flask import Flask, jsonify
import psutil
import random
import os
import time
import threading
import socket

app = Flask(__name__)

# Расширяем state для большего количества метрик
service_state = {
    'cpu_load': 0,
    'request_count': 0,
    'error_count': 0,
    'lock': threading.Lock()
}

# Статистика по эндпоинтам
endpoint_stats = {
    '/': 0,
    '/health': 0, 
    '/metrics': 0,
    '/stress': 0
}

def generate_load():
    """Функция для создания искусственной нагрузки"""
    while True:
        with service_state['lock']:
            # Случайные колебания нагрузки
            if random.random() > 0.7:
                service_state['cpu_load'] = min(100, service_state['cpu_load'] + random.randint(5, 25))
            else:
                service_state['cpu_load'] = max(0, service_state['cpu_load'] - random.randint(1, 15))
            
            # Случайные ошибки
            if random.random() < 0.05:  # 5% chance of error
                service_state['error_count'] += 1
                
        time.sleep(2)

# Запускаем генератор нагрузки
load_thread = threading.Thread(target=generate_load, daemon=True)
load_thread.start()

def get_system_metrics():
    """Получаем системные метрики"""
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    network = psutil.net_io_counters()
    
    return {
        'memory_total_gb': round(memory.total / (1024**3), 2),
        'memory_used_gb': round(memory.used / (1024**3), 2),
        'memory_percent': memory.percent,
        'disk_total_gb': round(disk.total / (1024**3), 2),
        'disk_used_gb': round(disk.used / (1024**3), 2),
        'disk_percent': disk.percent,
        'network_bytes_sent': network.bytes_sent,
        'network_bytes_recv': network.bytes_recv
    }

@app.route('/')
def hello():
    with service_state['lock']:
        service_state['request_count'] += 1
        endpoint_stats['/'] += 1
    
    return jsonify({
        "service": os.environ.get('SERVICE_NAME', 'fake-service'),
        "message": "Hello from Fake Service!",
        "version": "2.0.0",
        "created_by": "Илья Солнцев",
        "features": ["health-monitoring", "metrics", "load-testing", "real-time-dashboard"]
    })

@app.route('/health')
def health():
    with service_state['lock']:
        service_state['request_count'] += 1
        endpoint_stats['/health'] += 1
        current_cpu_load = service_state['cpu_load']
        total_requests = service_state['request_count']
        total_errors = service_state['error_count']
    
    system_metrics = get_system_metrics()
    
    # Имитация статуса сервиса
    status_options = ['healthy', 'degraded', 'unhealthy']
    weights = [0.80, 0.15, 0.05]
    service_status = random.choices(status_options, weights=weights)[0]
    
    # Задержка в зависимости от статуса
    if service_status == 'degraded':
        time.sleep(0.8)
    elif service_status == 'unhealthy':
        time.sleep(2.5)
    
    health_data = {
        "service_name": os.environ.get('SERVICE_NAME', 'fake-service'),
        "status": service_status,
        "timestamp": time.time(),
        "created_by": "Илья Солнцев",
        
        # Основные метрики
        "metrics": {
            "cpu_percent": current_cpu_load + random.uniform(0, 8),
            "memory_percent": system_metrics['memory_percent'],
            "memory_used_gb": system_metrics['memory_used_gb'],
            "disk_percent": system_metrics['disk_percent'],
            "disk_used_gb": system_metrics['disk_used_gb'],
            "response_time_ms": random.randint(15, 200),
            "network_mbps": round(random.uniform(10, 100), 2)
        },
        
        # Бизнес метрики
        "business_metrics": {
            "total_requests": total_requests,
            "requests_per_second": round(random.uniform(5, 50), 2),
            "error_rate": round((total_errors / max(total_requests, 1)) * 100, 2),
            "active_sessions": random.randint(100, 2000),
            "concurrent_users": random.randint(50, 500)
        },
        
        # Системные метрики
        "system_metrics": {
            "thread_count": random.randint(8, 32),
            "open_files": random.randint(100, 500),
            "uptime_hours": round(random.uniform(1, 720), 1),
            "garbage_collection_time_ms": random.randint(10, 100)
        },
        
        # Детали
        "details": {
            "endpoints_working": random.randint(3, 8),
            "last_error": "none" if service_status == 'healthy' else "high_latency",
            "cache_hit_rate": round(random.uniform(0.7, 0.99), 3),
            "database_connections": random.randint(5, 20)
        }
    }
    
    return jsonify(health_data)

@app.route('/metrics')
def metrics():
    with service_state['lock']:
        service_state['request_count'] += 1
        endpoint_stats['/metrics'] += 1
        current_cpu_load = service_state['cpu_load']
        total_requests = service_state['request_count']
        total_errors = service_state['error_count']
    
    system_metrics = get_system_metrics()
    
    metrics_output = f"""# HELP service_info Service information
# TYPE service_info gauge
service_info{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}",creator="Илья Солнцев",version="2.0.0"}} 1

# HELP service_cpu_percent CPU usage percentage
# TYPE service_cpu_percent gauge
service_cpu_percent{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {current_cpu_load}

# HELP service_memory_percent Memory usage percentage
# TYPE service_memory_percent gauge
service_memory_percent{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {system_metrics['memory_percent']}

# HELP service_memory_used_gb Memory used in GB
# TYPE service_memory_used_gb gauge
service_memory_used_gb{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {system_metrics['memory_used_gb']}

# HELP service_disk_percent Disk usage percentage
# TYPE service_disk_percent gauge
service_disk_percent{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {system_metrics['disk_percent']}

# HELP service_network_mbps Network throughput in Mbps
# TYPE service_network_mbps gauge
service_network_mbps{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {round(random.uniform(10, 100), 2)}

# HELP service_requests_total Total requests
# TYPE service_requests_total counter
service_requests_total{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {total_requests}

# HELP service_errors_total Total errors
# TYPE service_errors_total counter
service_errors_total{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {total_errors}

# HELP service_response_time_ms Response time in milliseconds
# TYPE service_response_time_ms gauge
service_response_time_ms{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {random.randint(15, 200)}

# HELP service_active_sessions Active sessions
# TYPE service_active_sessions gauge
service_active_sessions{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {random.randint(100, 2000)}

# HELP service_cache_hit_rate Cache hit rate
# TYPE service_cache_hit_rate gauge
service_cache_hit_rate{{service="{os.environ.get('SERVICE_NAME', 'fake-service')}"}} {round(random.uniform(0.7, 0.99), 3)}

# HELP service_health_status Service health status (0=unhealthy, 1=degraded, 2=healthy)
# TYPE service_health_status gauge
"""
    
    status_value = {"unhealthy": 0, "degraded": 1, "healthy": 2}
    current_status = "healthy" if current_cpu_load < 70 else "degraded"
    metrics_output += f'service_health_status{{service="{os.environ.get("SERVICE_NAME", "fake-service")}"}} {status_value[current_status]}\n'
    
    return metrics_output

@app.route('/detailed-metrics')
def detailed_metrics():
    """Расширенные метрики для дашборда"""
    with service_state['lock']:
        service_state['request_count'] += 1
        current_cpu_load = service_state['cpu_load']
        total_requests = service_state['request_count']
        total_errors = service_state['error_count']
    
    system_metrics = get_system_metrics()
    
    detailed_data = {
        "service_name": os.environ.get('SERVICE_NAME', 'fake-service'),
        "created_by": "Илья Солнцев",
        "timestamp": time.time(),
        
        "performance_metrics": {
            "cpu_load": current_cpu_load,
            "memory_usage_gb": system_metrics['memory_used_gb'],
            "memory_percent": system_metrics['memory_percent'],
            "disk_usage_gb": system_metrics['disk_used_gb'],
            "disk_percent": system_metrics['disk_percent'],
            "network_throughput_mbps": round(random.uniform(10, 100), 2),
            "response_time_p95_ms": random.randint(50, 300)
        },
        
        "business_metrics": {
            "total_requests": total_requests,
            "requests_per_second": round(random.uniform(5, 50), 2),
            "error_count": total_errors,
            "error_rate": round((total_errors / max(total_requests, 1)) * 100, 2),
            "active_users": random.randint(100, 2000),
            "concurrent_sessions": random.randint(50, 500),
            "throughput_mbps": round(random.uniform(1, 10), 2)
        },
        
        "quality_metrics": {
            "availability_percent": round(random.uniform(99.5, 99.99), 2),
            "sla_compliance": round(random.uniform(98, 100), 1),
            "cache_efficiency": round(random.uniform(0.7, 0.99), 3),
            "database_performance_ms": random.randint(5, 50)
        },
        
        "endpoint_stats": endpoint_stats,
        
        "system_info": {
            "hostname": socket.gethostname(),
            "uptime_hours": round(random.uniform(1, 720), 1),
            "version": "2.0.0",
            "thread_count": random.randint(8, 32)
        }
    }
    
    return jsonify(detailed_data)

@app.route('/stress/<int:duration>')
def stress_test(duration):
    with service_state['lock']:
        service_state['request_count'] += 1
        endpoint_stats['/stress'] += 1
        service_state['cpu_load'] = min(100, service_state['cpu_load'] + 60)
    
    def reduce_load():
        time.sleep(duration)
        with service_state['lock']:
            service_state['cpu_load'] = max(0, service_state['cpu_load'] - 60)
    
    threading.Thread(target=reduce_load, daemon=True).start()
    
    return jsonify({
        "message": f"Stress test started for {duration} seconds",
        "current_cpu_load": service_state['cpu_load'],
        "created_by": "Илья Солнцев"
    })

if __name__ == '__main__':
    print(f"🚀 Starting Fake Service v2.0.0 (Created by Илья Солнцев)")
    app.run(host='0.0.0.0', port=5000, debug=False)