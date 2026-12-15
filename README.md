# ToDo API · FastAPI

Учебный проект [akkert42](https://github.com/akkert42) для управления задачами по матрице Эйзенхауэра. В версии 6.0 пользователь видит свои задачи и статистику, а администратор может работать со всеми задачами.

## Запуск в PowerShell

Понадобятся Python 3.12 и PostgreSQL. Подойдёт локальная база или Supabase. Выполните команды из корня проекта.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

Скопируйте сгенерированный ключ в поле `SECRET_KEY` файла `.env`. В `DATABASE_URL` укажите строку подключения к своей базе. Для Supabase используйте **Connect → Transaction pooler** и оставьте `DATABASE_SSL=require`. Для локального PostgreSQL без TLS задайте `DATABASE_SSL=disable`.

По умолчанию приложение создаёт схему `todo_part6` и таблицы `users` и `tasks`. Учётной записи PostgreSQL понадобятся права на создание схемы и таблиц. Файл `.env` исключён из Git.

```powershell
.\.venv\Scripts\python.exe test_connection.py
.\.venv\Scripts\python.exe main.py
```

Скрипт проверки создаёт временного пользователя и задачу, проверяет связь между ними и удаляет обе записи. После запуска приложения откройте [Swagger UI](http://127.0.0.1:8000/docs) или [проверьте соединение с базой](http://127.0.0.1:8000/api/v2/health).

## Первая задача в Swagger UI

1. Вызовите `POST /api/v2/auth/register`. Укажите свой `nickname`, e-mail и пароль.
2. Нажмите **Authorize**. В поле `username` введите e-mail, в поле `password` — пароль.
3. Откройте `POST /api/v2/tasks`, нажмите **Try it out** и отправьте пример ниже.
4. Проверьте результат через `GET /api/v2/tasks` и `GET /api/v2/stats`.

```json
{
  "title": "Проверить статистику задач",
  "is_important": true,
  "deadline_at": null
}
```

Важная задача без срока попадёт в **Q2**. Если указать сегодняшнюю дату в формате `YYYY-MM-DD`, задача станет срочной и попадёт в **Q1**. Планировщик пересчитывает срочность незавершённых задач каждый день в 09:00 по Москве.

## Тесты без подключения к БД

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Тесты проверяют выбор квадранта, сообщения о сроках, валидацию изменений и настройки авторизации в OpenAPI.

Проект адаптирован из [учебной версии FastApi, часть 6, коммит `6aad189`](https://api.github.com/repositories/1479251654/commits/6aad18934c44b77ce201137b0780f2f27120ac2c).
