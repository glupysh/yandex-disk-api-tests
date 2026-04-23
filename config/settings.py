import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk"
    OAUTH_TOKEN = os.getenv("YANDEX_DISK_TOKEN")
    TIMEOUT = 30

    # Тестовые данные
    TEST_FOLDER = "test_folder"
    TEST_FILE = "test_file.txt"
    TEST_FILE_CONTENT = "Hello, Yandex Disk API!"

    # Негативные тесты
    NONEXISTENT_PATH = "/nonexistent_path_12345"