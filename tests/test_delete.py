import time
from config.settings import Config


class TestDeleteMethods:

    def test_delete_file_success(self, disk_client, test_file):
        """DELETE: Успешное удаление файла"""
        response = disk_client.delete_resource(test_file, permanently=True)
        assert response.status_code in [202, 204]

        metadata = disk_client.get_metadata(test_file)
        assert metadata.status_code == 404

    def test_delete_folder_success(self, disk_client, test_folder):
        """DELETE: Успешное удаление папки"""
        response = disk_client.delete_resource(test_folder, permanently=True)
        assert response.status_code in [202, 204]

        metadata = disk_client.get_metadata(test_folder)
        assert metadata.status_code == 404

    def test_delete_to_trash(self, disk_client, test_file):
        """DELETE: Удаление файла в корзину (не окончательно)"""
        response = disk_client.delete_resource(test_file, permanently=False)
        assert response.status_code in [202, 204]

        metadata = disk_client.get_metadata(test_file)
        assert metadata.status_code == 404

        trash_content = disk_client.get_trash_content()
        assert trash_content.status_code == 200

    def test_clear_trash(self, disk_client, test_file):
        """DELETE: Очистка корзины"""
        disk_client.delete_resource(test_file, permanently=False)

        response = disk_client.clear_trash()
        assert response.status_code in [202, 204]

        time.sleep(1)
        trash_content = disk_client.get_trash_content()
        assert trash_content.status_code == 200
        assert len(trash_content.json().get("_embedded", {}).get("items", [])) == 0

    def test_delete_nonexistent_resource(self, disk_client):
        """DELETE: Удаление несуществующего ресурса (негативный)"""
        response = disk_client.delete_resource(Config.NONEXISTENT_PATH)
        assert response.status_code == 404

        data = response.json()
        assert "error" in data