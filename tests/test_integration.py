import time
from utils.helpers import generate_test_path
from config.settings import Config


class TestIntegrationScenarios:

    def test_full_file_lifecycle(self, disk_client):
        """Интеграционный тест: полный жизненный цикл файла"""
        file_path = generate_test_path("lifecycle_file")

        upload_response = disk_client.get_upload_link(file_path, overwrite=True)
        assert upload_response.status_code == 200
        upload_url = upload_response.json()["href"]

        content = Config.TEST_FILE_CONTENT.encode()
        upload_file_response = disk_client.upload_file_content(upload_url, content)
        assert upload_file_response.status_code == 201

        metadata = disk_client.get_metadata(file_path)
        assert metadata.status_code == 200
        assert metadata.json()["size"] == len(content)

        publish_response = disk_client.publish_resource(file_path)
        assert publish_response.status_code == 200

        download_response = disk_client.get_download_link(file_path)
        assert download_response.status_code == 200

        unpublish_response = disk_client.unpublish_resource(file_path)
        assert unpublish_response.status_code == 200

        delete_response = disk_client.delete_resource(file_path, permanently=True)
        assert delete_response.status_code in [202, 204]

        final_metadata = disk_client.get_metadata(file_path)
        assert final_metadata.status_code == 404

    def test_folder_operations(self, disk_client):
        """Интеграционный тест: операции с папкой"""
        folder_path = generate_test_path("integration_folder")
        copied_folder = generate_test_path("copy_integration_folder")

        create_response = disk_client.create_folder(folder_path)
        assert create_response.status_code in [201, 202]

        file_path = f"{folder_path}/{Config.TEST_FILE}"
        upload_link = disk_client.get_upload_link(file_path, overwrite=True)
        assert upload_link.status_code == 200
        disk_client.upload_file_content(upload_link.json()["href"],
                                        Config.TEST_FILE_CONTENT.encode())

        copy_response = disk_client.copy_resource(folder_path, copied_folder)
        assert copy_response.status_code in [201, 202]

        time.sleep(1)

        copied_metadata = disk_client.get_metadata(copied_folder)
        assert copied_metadata.status_code == 200
        assert copied_metadata.json()["type"] == "dir"

        copied_file_path = f"{copied_folder}/{Config.TEST_FILE}"
        copied_file_metadata = disk_client.get_metadata(copied_file_path)
        assert copied_file_metadata.status_code == 200
        assert copied_file_metadata.json()["type"] == "file"

        disk_client.delete_resource(folder_path, permanently=True)
        disk_client.delete_resource(copied_folder, permanently=True)

    def test_publish_and_download(self, disk_client, test_file):
        """Интеграционный тест: публикация и скачивание файла"""
        publish_response = disk_client.publish_resource(test_file)
        assert publish_response.status_code == 200

        metadata = disk_client.get_metadata(test_file)
        assert metadata.status_code == 200
        public_url = metadata.json().get("public_url")
        assert public_url is not None

        download_response = disk_client.get_download_link(test_file)
        assert download_response.status_code == 200

        unpublish_response = disk_client.unpublish_resource(test_file)
        assert unpublish_response.status_code == 200

        metadata_after = disk_client.get_metadata(test_file)
        assert "public_url" not in metadata_after.json()