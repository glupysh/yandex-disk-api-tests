import time
from config.settings import Config
from utils.helpers import generate_test_path


class TestPutMethods:

    def test_create_folder(self, disk_client):
        """PUT: Создание новой папки"""
        folder_path = generate_test_path("created_folder")
        response = disk_client.create_folder(folder_path)
        assert response.status_code in [201, 202]

        metadata = disk_client.get_metadata(folder_path)
        assert metadata.status_code == 200
        assert metadata.json()["type"] == "dir"

        disk_client.delete_resource(folder_path, permanently=True)

    def test_publish_resource(self, disk_client, test_file):
        """PUT: Публикация файла"""
        response = disk_client.publish_resource(test_file)
        assert response.status_code == 200

        data = response.json()
        assert "href" in data
        assert "method" in data

        metadata = disk_client.get_metadata(test_file)
        assert metadata.status_code == 200
        assert "public_url" in metadata.json()

    def test_unpublish_resource(self, disk_client, test_file):
        """PUT: Отмена публикации файла"""
        disk_client.publish_resource(test_file)

        response = disk_client.unpublish_resource(test_file)
        assert response.status_code == 200

        metadata = disk_client.get_metadata(test_file)
        assert metadata.status_code == 200
        assert "public_url" not in metadata.json()

    def test_restore_from_trash(self, disk_client, test_file):
        """PUT: Восстановление файла из корзины"""
        disk_client.delete_resource(test_file, permanently=False)
        time.sleep(1)

        trash = disk_client.get_trash_content().json()
        items = trash.get("_embedded", {}).get("items", [])

        trash_path = None
        for item in items:
            if item.get("origin_path") == f"disk:{test_file}":
                trash_path = item.get("path")
                break

        response = disk_client.restore_from_trash(trash_path)
        assert response.status_code in [201, 202]

    def test_publish_nonexistent_resource(self, disk_client):
        """PUT: Публикация несуществующего ресурса (негативный)"""
        response = disk_client.publish_resource(Config.NONEXISTENT_PATH)
        assert response.status_code == 404

        data = response.json()
        assert "error" in data
