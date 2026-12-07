# Toy Store

Toy Store — демонстрационный каталог детских игрушек на Django. Первый этап включает каталог, карточки товаров, Django Admin, тестовые данные, поиск, фильтрацию и сортировку.

## Требования

- Python 3.11 или новее
- SQLite (входит в стандартную поставку Python)

## Локальный запуск

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_store
python manage.py createsuperuser
python manage.py runserver
```

SQLite-база создаётся в `db.sqlite3` в корне проекта. Команду `seed_store` можно безопасно запускать повторно: она не создаёт дубликатов и не удаляет пользовательские товары.

Для локальной разработки ключ Django создаётся автоматически при запуске. В production перед отключением `DEBUG` необходимо задать постоянный `DJANGO_SECRET_KEY` через окружение.

После запуска доступны:

- Главная: http://127.0.0.1:8000/
- Каталог: http://127.0.0.1:8000/catalog/
- Карточка товара: http://127.0.0.1:8000/catalog/seed-wooden-town-constructor/
- Django Admin: http://127.0.0.1:8000/admin/

Примеры каталога:

- `http://127.0.0.1:8000/catalog/?q=городок`
- `http://127.0.0.1:8000/catalog/?category=seed-constructors&min_price=1000&sort=price_asc`

## Автоматические тесты

```bash
python manage.py test catalog
python manage.py test
```

## Ограничения демонстрационной версии

Это первый этап проекта: доступны просмотр каталога и управление товарами через Admin. Корзина, оформление заказов, онлайн-оплата и доставка пока не реализованы.
