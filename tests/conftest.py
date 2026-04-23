import pytest
import time
from api.client import YandexDiskClient
from utils.helpers import generate_test_path
from config.settings import Config


@pytest.fixture(scope="session")
def disk_client():
    client = YandexDiskClient()
    yield client
    client.clear_trash()


@pytest.fixture(scope="function")
def test_folder(disk_client):
    folder_path = generate_test_path("folder")
    response = disk_client.create_folder(folder_path)
    assert response.status_code in [201, 202]
    time.sleep(1)
    yield folder_path
    disk_client.delete_resource(folder_path, permanently=True)
    disk_client.clear_trash()


@pytest.fixture(scope="function")
def test_file(disk_client, test_folder):
    file_path = f"{test_folder}/{Config.TEST_FILE}"

    response = disk_client.get_upload_link(file_path, overwrite=True)
    assert response.status_code == 200
    upload_url = response.json().get("href")

    content = Config.TEST_FILE_CONTENT.encode()
    upload_response = disk_client.upload_file_content(upload_url, content)
    assert upload_response.status_code == 201

    yield file_path
    disk_client.delete_resource(file_path, permanently=True)
    disk_client.clear_trash()