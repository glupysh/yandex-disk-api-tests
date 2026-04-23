import time
import uuid


def generate_test_path(prefix="test"):
    """Генерирует уникальный путь для тестового ресурса"""
    timestamp = int(time.time())
    unique_id = str(uuid.uuid4())[:8]
    return f"/{prefix}_{timestamp}_{unique_id}"

def assert_required_fields(data, required_fields):
    """Проверяет наличие обязательных полей в ответе"""
    for field in required_fields:
        assert field in data, f"Field '{field}' not found in response"