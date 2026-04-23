# Яндекс.Диск API автотесты

Проект с автотестами для API Яндекс.Диска. Тесты покрывают основные методы API: GET, POST, PUT, DELETE.

## 📋 Содержание

- [Требования](#требования)
- [Установка](#установка)
- [Настройка](#настройка)
- [Запуск тестов](#запуск-тестов)
- [Структура проекта](#структура-проекта)
- [Клиент API](#клиент-api)
- [Покрытие API](#покрытие-api)
- [Тесты](#тесты)
- [Лицензия](#лицензия)

## ⚙️ Требования

- Python 3.10+
- OAuth-токен Яндекс.Диска

## 🚀 Установка

```bash
# Клонируйте репозиторий
git clone https://github.com/glupysh/yandex-disk-api-tests.git
cd yandex-disk-api-tests

# Создайте виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows

# Установите зависимости
pip install -r requirements.txt
```

## 🔧 Настройка

### Получение OAuth-токена

1. Создайте приложение на [oauth.yandex.ru](https://oauth.yandex.ru)
2. Добавьте права доступа:
   - `cloud_api:disk.write` — запись на Диск
   - `cloud_api:disk.read` — чтение Диска
   - `cloud_api:disk.info` — информация о Диске
3. Получите токен по ссылке:
   ```
   https://oauth.yandex.ru/authorize?response_type=token&client_id=ВАШ_CLIENT_ID
   ```

### Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```env
YANDEX_DISK_TOKEN=ваш_токен_здесь
```

## ▶️ Запуск тестов

```bash
# Все тесты
pytest tests/ -v

# Конкретный файл
pytest tests/test_get.py -v

# Конкретный тест
pytest tests/test_get.py::TestGetMethods::test_get_disk_info -v

# С выводом логов
pytest tests/ -v -s

# С отчётом Allure
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

## 📁 Структура проекта

```
yandex-disk-api-tests/
├── api/
│   └── client.py              # Полноценный клиент API
├── config/
│   └── settings.py            # Настройки (URL, токен, таймауты)
├── tests/
│   ├── conftest.py            # Фикстуры
│   ├── test_get.py            # GET тесты
│   ├── test_post.py           # POST тесты
│   ├── test_put.py            # PUT тесты
│   ├── test_delete.py         # DELETE тесты
│   └── test_integration.py    # Интеграционные тесты
├── utils/
│   └── helpers.py             # Вспомогательные функции
├── .env.example               # Пример файла с переменными
├── .gitignore
├── pytest.ini                 # Конфигурация pytest
├── requirements.txt           # Зависимости
└── README.md                  # Этот файл
```

## 🔌 Клиент API

`api/client.py` — это **полноценный клиент** для работы с API Яндекс.Диска.

### Особенности клиента

| Особенность | Описание |
|-------------|----------|
| **Полное покрытие** | Реализованы все методы API (GET, POST, PUT, DELETE) |
| **Все параметры** | Поддерживаются все опциональные параметры из документации |
| **Готов к расширению** | Легко добавлять новые тесты, не меняя клиент |
| **Логирование** | Автоматическое логирование всех запросов и ответов |

## 📊 Покрытие API

| Метод | Эндпоинт | Операция | Тест(ы) |
|-------|----------|----------|---------|
| **GET** | `/disk` | Информация о диске | `test_get_disk_info` |
| | `/resources` | Метаданные папки/файла | `test_get_folder_metadata`, `test_get_file_metadata` |
| | `/resources/download` | Ссылка на скачивание | `test_get_download_link` |
| | `/resources/upload` | Ссылка на загрузку | `test_get_upload_link` |
| | `/trash/resources` | Содержимое корзины | `test_get_trash_content` |
| **POST** | `/resources/copy` | Копирование | `test_copy_file`, `test_copy_folder` |
| | `/resources/move` | Перемещение | `test_move_file`, `test_move_folder` |
| **PUT** | `/resources` | Создание папки | `test_create_folder` |
| | `/resources/publish` | Публикация | `test_publish_resource` |
| | `/resources/unpublish` | Отмена публикации | `test_unpublish_resource` |
| | `/trash/resources/restore` | Восстановление из корзины | `test_restore_from_trash` |
| **DELETE** | `/resources` | Окончательное удаление | `test_delete_file_success`, `test_delete_folder_success` |
| | `/resources` | Удаление в корзину | `test_delete_to_trash` |
| | `/trash/resources` | Очистка корзины | `test_clear_trash` |

## 📝 Тесты

### Позитивные тесты (21)
- GET: получение информации, метаданных, ссылок
- POST: копирование, перемещение файлов и папок
- PUT: создание папок, публикация, восстановление из корзины
- DELETE: удаление файлов, папок, очистка корзины
- Интеграционные: полные сценарии

### Негативные тесты (4)
- Запрос несуществующего ресурса (404)
- Публикация несуществующего ресурса (404)
- Удаление несуществующего ресурса (404)
- Копирование в то же место (409)

## 📄 Лицензия

Проект создан в рамках тестового задания на вакансию стажера «Инженер по автоматизации тестирования  в Финтех».
