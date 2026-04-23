import time
from config.settings import Config
from utils.helpers import generate_test_path


class TestPostMethods:

    def test_copy_file(self, disk_client, test_file, test_folder):
        """POST: Копирование файла"""
        new_file_path = f"{test_folder}/copy_{Config.TEST_FILE}"
        response = disk_client.copy_resource(test_file, new_file_path)
        assert response.status_code in [201, 202]

        time.sleep(1)
        metadata = disk_client.get_metadata(new_file_path)
        assert metadata.status_code == 200
        assert metadata.json()["type"] == "file"

        disk_client.delete_resource(new_file_path, permanently=True)

    def test_move_file(self, disk_client, test_file, test_folder):
        """POST: Перемещение файла"""
        moved_file_path = f"{test_folder}/move_{Config.TEST_FILE}"
        response = disk_client.move_resource(test_file, moved_file_path)
        assert response.status_code in [201, 202]

        time.sleep(1)
        new_metadata = disk_client.get_metadata(moved_file_path)
        assert new_metadata.status_code == 200
        assert new_metadata.json()["type"] == "file"

        old_metadata = disk_client.get_metadata(test_file)
        assert old_metadata.status_code == 404

        disk_client.delete_resource(moved_file_path, permanently=True)

    def test_copy_folder(self, disk_client, test_folder):
        """POST: Копирование папки"""
        new_folder_path = generate_test_path("copy_folder")
        response = disk_client.copy_resource(test_folder, new_folder_path)
        assert response.status_code in [201, 202]

        time.sleep(1)
        metadata = disk_client.get_metadata(new_folder_path)
        assert metadata.status_code == 200
        assert metadata.json()["type"] == "dir"

        disk_client.delete_resource(new_folder_path, permanently=True)

    def test_move_folder(self, disk_client, test_folder):
        """POST: Перемещение папки"""
        moved_folder_path = generate_test_path("move_folder")
        response = disk_client.move_resource(test_folder, moved_folder_path)
        assert response.status_code in [201, 202]

        time.sleep(1)
        new_metadata = disk_client.get_metadata(moved_folder_path)
        assert new_metadata.status_code == 200
        assert new_metadata.json()["type"] == "dir"

        old_metadata = disk_client.get_metadata(test_folder)
        assert old_metadata.status_code == 404

        disk_client.delete_resource(moved_folder_path, permanently=True)

    def test_copy_to_same_location(self, disk_client, test_file):
        """POST: Копирование файла в то же место (негативный)"""
        response = disk_client.copy_resource(test_file, test_file)
        assert response.status_code == 409

        data = response.json()
        assert "error" in data