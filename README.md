# Organizations API

## Описание ✨
Проект реализует REST API для справочника организаций, зданий и видов деятельности на FastAPI.
В основе используется паттерн Unit of Work, что упрощает управление транзакциями и изолирует бизнес‑логику.
Дополнительно настроены миграции Alembic, работа через SQLAlchemy и схема данных на Pydantic.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-FB3C01?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.8-3776AB?style=for-the-badge&logo=pydantic&logoColor=white)

## Содержание
1) [Быстрый старт](#quick_start)
2) [Запуск в Docker](#docker)
3) [Endpoints](#endpoints)
4) [Структура проекта](#project_structure)

## <a id="quick_start">Быстрый старт</a> 🚀
- Создать виртуальное окружение: `python -m venv .venv`
- Активировать окружение
  - Windows: `.venv\\Scripts\\activate`
  - Linux/macOS: `source .venv/bin/activate`
- Установить poetry: `pip install poetry`
- Установить зависимости: `poetry install`

### Переменные окружения
**.env**
```
MODE=DEV
API_KEY=dev-key
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/app_db
```

**.test.env**
```
MODE=TEST
API_KEY=dev-key
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/app_db
```

### Запуск приложения
- `poetry run alembic upgrade head`
- `poetry run uvicorn src.main:app --reload`

### Alembic команды
- `alembic revision --autogenerate -m "initial"`
- `alembic upgrade head`
- `alembic downgrade -1`

### Ruff команды
- `ruff check . --config=pyproject.toml`

### Документация API
- Swagger UI: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`
- Базовый префикс: `http://localhost:8000/api/v1`
- Заголовок ключа: `X-API-Key`

## <a id="docker">Запуск в Docker</a> 🐳
- `docker compose up --build -d`
- `docker compose exec api alembic upgrade head`

В docker-compose используется Postgres и переменная `DATABASE_URL` настроена на контейнер базы данных.

## <a id="endpoints">Endpoints</a>
- Список зданий: `GET /api/v1/buildings/`
- Организации в здании: `GET /api/v1/buildings/{building_id}/organizations`
- Организация по id: `GET /api/v1/organizations/{organization_id}`
- Поиск по названию: `GET /api/v1/organizations/search?name=...`
- Организации по виду деятельности: `GET /api/v1/organizations/by-activity/{activity_id}`
- Поиск по виду деятельности с деревом: `GET /api/v1/organizations/search/by-activity?name=...`
- По радиусу: `GET /api/v1/organizations/geo/radius?lat=...&lon=...&radius_km=...`
- По прямоугольнику: `GET /api/v1/organizations/geo/box?lat_min=...&lat_max=...&lon_min=...&lon_max=...`

## <a id="project_structure">Структура проекта</a> 📂
```
.
├── alembic
│   ├── versions
│   └── ...
│
├── src
│   ├── api
│   │   └── v1
│   │       ├── routers
│   │       │   ├── buildings.py
│   │       │   └── organizations.py
│   │       └── services
│   │           ├── buildings.py
│   │           └── organizations.py
│   │
│   ├── database
│   │   └── ...
│   │
│   ├── models
│   │   └── ...
│   │
│   ├── repositories
│   │   └── ...
│   │
│   ├── schemas
│   │   └── ...
│   │
│   ├── utils
│   │   └── ...
│   │
│   ├── config.py
│   ├── main.py
│   └── metadata.py
│
├── tests
│   └── ...
│
├── .test.env
├── pyproject.toml
└── README.md
```

### Преимущества Unit of Work
Unit of Work объединяет операции с базой в одну транзакцию и упрощает управление состоянием данных.

Ключевые преимущества:
- Целостность данных через единый контекст транзакции
- Снижение числа запросов за счет пакетной работы
- Явное управление состояниями объектов
- Чистое разделение бизнес‑логики и слоя хранения
- Упрощение изолированных тестов
- Удобное расширение сложных операций

### Как взаимодействуют компоненты
1) Запрос приходит в роутер `api/v1/routers/*.py`
2) Роутер вызывает сервис `api/v1/services/*.py`
3) Сервис работает через Unit of Work и репозитории `repositories/*.py`
4) Репозитории обращаются к моделям `models/*.py` и БД
5) Ответ формируется схемами `schemas/*.py` и возвращается в JSON
