from flask import Blueprint, jsonify
import time
from .app import service_metrics, health_history, SERVICES

grafana_bp = Blueprint('grafana', __name__)

@grafana_bp.route('/api/grafana/search')
def grafana_search():
    """Grafana search endpoint"""
    return jsonify([
        'cpu_usage',
        'memory_usage', 
        'disk_usage',
        'network_throughput',
        'response_time',
        'request_rate',
        'error_rate'
    ])

@grafana_bp.route('/api/grafana/query', methods=['POST'])
def grafana_query():
    """Grafana query endpoint"""
    # Это упрощенная реализация для демонстрации
    # В реальном сценарии здесь был бы парсинг запроса от Grafana
    data = {
        "series": [
            {
                "name": "CPU Usage",
                "columns": ["time", "value"],
                "values": [[int(time.time() * 1000), 45.5]]
            }
        ]
    }
    return jsonify(data)