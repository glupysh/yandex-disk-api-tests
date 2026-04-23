import requests
import logging
from config.settings import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class YandexDiskClient:
    def __init__(self, token=None):
        self.token = token or Config.OAUTH_TOKEN
        self.base_url = Config.BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"OAuth {self.token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", Config.TIMEOUT)

        logger.info(f"{method} {url}")
        response = self.session.request(method, url, **kwargs)
        logger.info(f"Response status: {response.status_code}")

        return response

    # ========== GET методы ==========
    def get_disk_info(self, fields=None, extra_fields=None):
        """Получить метаинформацию о диске пользователя"""
        params = {}
        if fields:
            params["fields"] = fields
        if extra_fields:
            params["extra_fields"] = extra_fields
        return self._request("GET", "", params=params)

    def get_metadata(self, path, fields=None, limit=None, offset=None,
                     preview_crop=None, preview_size=None, sort=None):
        """Получить метаинформацию о файле или каталоге"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
        if preview_crop:
            params["preview_crop"] = str(preview_crop).lower()
        if preview_size:
            params["preview_size"] = preview_size
        if sort:
            params["sort"] = sort
        return self._request("GET", "/resources", params=params)

    def get_upload_link(self, path, fields=None, overwrite=False):
        """Получить ссылку для загрузки файла"""
        params = {"path": path, "overwrite": str(overwrite).lower()}
        if fields:
            params["fields"] = fields
        return self._request("GET", "/resources/upload", params=params)

    def get_download_link(self, path, fields=None):
        """Получить ссылку на скачивание файла"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        return self._request("GET", "/resources/download", params=params)

    def get_files_list(self, fields=None, limit=None, media_type=None,
                       offset=None, preview_crop=None, preview_size=None, sort=None):
        """Получить список файлов упорядоченный по имени"""
        params = {}
        if fields:
            params["fields"] = fields
        if limit:
            params["limit"] = limit
        if media_type:
            params["media_type"] = media_type
        if offset:
            params["offset"] = offset
        if preview_crop:
            params["preview_crop"] = str(preview_crop).lower()
        if preview_size:
            params["preview_size"] = preview_size
        if sort:
            params["sort"] = sort
        return self._request("GET", "/resources/files", params=params)

    def get_last_uploaded(self, fields=None, limit=None, media_type=None,
                          preview_crop=None, preview_size=None):
        """Получить список файлов упорядоченный по дате загрузки"""
        params = {}
        if fields:
            params["fields"] = fields
        if limit:
            params["limit"] = limit
        if media_type:
            params["media_type"] = media_type
        if preview_crop:
            params["preview_crop"] = str(preview_crop).lower()
        if preview_size:
            params["preview_size"] = preview_size
        return self._request("GET", "/resources/last-uploaded", params=params)

    def get_public_resources(self, fields=None, limit=None, offset=None,
                             preview_crop=None, preview_size=None, type=None):
        """Получить список опубликованных ресурсов"""
        params = {}
        if fields:
            params["fields"] = fields
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
        if preview_crop:
            params["preview_crop"] = str(preview_crop).lower()
        if preview_size:
            params["preview_size"] = preview_size
        if type:
            params["type"] = type
        return self._request("GET", "/resources/public", params=params)

    def get_short_info(self, path):
        """Проверить доступ пользователя к ресурсу"""
        params = {"path": path}
        return self._request("GET", "/resources/short-info", params=params)

    def get_trash_content(self, path=None, fields=None, limit=None, offset=None,
                          preview_crop=None, preview_size=None, sort=None):
        """Получить содержимое Корзины"""
        params = {}
        if path:
            params["path"] = path
        if fields:
            params["fields"] = fields
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
        if preview_crop:
            params["preview_crop"] = str(preview_crop).lower()
        if preview_size:
            params["preview_size"] = preview_size
        if sort:
            params["sort"] = sort
        return self._request("GET", "/trash/resources", params=params)

    # ========== POST методы ==========
    def copy_resource(self, from_path, to_path, fields=None, force_async=False, overwrite=False):
        """Скопировать файл или папку"""
        params = {
            "from": from_path,
            "path": to_path,
            "overwrite": str(overwrite).lower()
        }
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        return self._request("POST", "/resources/copy", params=params)

    def move_resource(self, from_path, to_path, fields=None, force_async=False, overwrite=False):
        """Переместить файл или папку"""
        params = {
            "from": from_path,
            "path": to_path,
            "overwrite": str(overwrite).lower()
        }
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        return self._request("POST", "/resources/move", params=params)

    def upload_file_from_url(self, path, url, disable_redirects=False, fields=None):
        """Загрузить файл в Диск по URL"""
        params = {"path": path, "url": url}
        if disable_redirects:
            params["disable_redirects"] = "true"
        if fields:
            params["fields"] = fields
        return self._request("POST", "/resources/upload", params=params)

    def save_public_to_disk(self, public_key, fields=None, force_async=False,
                            name=None, path=None, save_path=None):
        """Сохранить публичный ресурс в папку Загрузки"""
        params = {"public_key": public_key}
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        if name:
            params["name"] = name
        if path:
            params["path"] = path
        if save_path:
            params["save_path"] = save_path
        return self._request("POST", "/public/resources/save-to-disk", params=params)

    # ========== PUT методы ==========
    def create_folder(self, path, fields=None):
        """Создать папку"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        return self._request("PUT", "/resources", params=params)

    def publish_resource(self, path, allow_address_access=None, fields=None):
        """Опубликовать ресурс"""
        params = {"path": path}
        if allow_address_access is not None:
            params["allow_address_access"] = str(allow_address_access).lower()
        if fields:
            params["fields"] = fields
        return self._request("PUT", "/resources/publish", params=params)

    def unpublish_resource(self, path, fields=None):
        """Отменить публикацию ресурса"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        return self._request("PUT", "/resources/unpublish", params=params)

    def upload_file_content(self, upload_url, content):
        """Загрузить содержимое файла по полученной ссылке"""
        response = self.session.put(upload_url, data=content, timeout=Config.TIMEOUT)
        return response

    def restore_from_trash(self, path, fields=None, force_async=False, name=None, overwrite=False):
        """Восстановить ресурс из Корзины"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        if name:
            params["name"] = name
        if overwrite:
            params["overwrite"] = str(overwrite).lower()
        return self._request("PUT", "/trash/resources/restore", params=params)

    def update_public_settings(self, path, settings, fields=None):
        """Обновить настройки публичных ссылок"""
        params = {"path": path}
        if fields:
            params["fields"] = fields
        return self._request("PUT", "/public/resources/public-settings",
                            params=params, json=settings)

    # ========== DELETE методы ==========
    def delete_resource(self, path, fields=None, force_async=False, md5=None, permanently=False):
        """Удалить файл или папку"""
        params = {
            "path": path,
            "permanently": str(permanently).lower()
        }
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        if md5:
            params["md5"] = md5
        return self._request("DELETE", "/resources", params=params)

    def clear_trash(self, fields=None, force_async=False, path=None):
        """Очистить Корзину"""
        params = {}
        if fields:
            params["fields"] = fields
        if force_async:
            params["force_async"] = "true"
        if path:
            params["path"] = path
        return self._request("DELETE", "/trash/resources", params=params)