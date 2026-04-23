from config.settings import Config
from utils.helpers import assert_required_fields


class TestGetMethods:

    def test_get_disk_info(self, disk_client):
        """GET: Получение информации о диске"""
        response = disk_client.get_disk_info()
        assert response.status_code == 200

        data = response.json()
        assert_required_fields(data, ["total_space", "used_space", "trash_size"])

    def test_get_folder_metadata(self, disk_client, test_folder):
        """GET: Получение метаинформации о папке"""
        response = disk_client.get_metadata(test_folder)
        assert response.status_code == 200

        data = response.json()
        assert data["type"] == "dir"
        assert data["path"] == f"disk:{test_folder}"

    def test_get_file_metadata(self, disk_client, test_file):
        """GET: Получение метаинформации о файле"""
        response = disk_client.get_metadata(test_file)
        assert response.status_code == 200

        data = response.json()
        assert data["type"] == "file"
        assert data["path"] == f"disk:{test_file}"
        assert_required_fields(data, ["md5", "size", "mime_type"])

    def test_get_download_link(self, disk_client, test_file):
        """GET: Получение ссылки для скачивания"""
        response = disk_client.get_download_link(test_file)
        assert response.status_code == 200

        data = response.json()
        assert_required_fields(data, ["href", "method"])
        assert data["method"] == "GET"

    def test_get_upload_link(self, disk_client, test_folder):
        """GET: Получение ссылки для загрузки"""
        file_path = f"{test_folder}/{Config.TEST_FILE}"
        response = disk_client.get_upload_link(file_path, overwrite=True)
        assert response.status_code == 200

        data = response.json()
        assert_required_fields(data, ["href", "method"])

    def test_get_trash_content(self, disk_client, test_file):
        """GET: Получение содержимого корзины"""
        delete_response = disk_client.delete_resource(test_file, permanently=False)
        assert delete_response.status_code in [202, 204]

        response = disk_client.get_trash_content(limit=10)
        assert response.status_code == 200

        data = response.json()
        assert "_embedded" in data
        assert "items" in data["_embedded"]

    def test_get_nonexistent_resource(self, disk_client):
        """GET: Запрос несуществующего ресурса"""
        response = disk_client.get_metadata(Config.NONEXISTENT_PATH)
        assert response.status_code == 404

        data = response.json()
        assert "error" in data
