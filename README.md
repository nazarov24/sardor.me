# Портфолио / резюме-блог

Django 5 + PostgreSQL 16 + Docker. Весь контент редактируется в админке.

## Запуск

```bash
cp .env.example .env   # заполнить секреты (уже сделано на этом сервере)
docker compose up -d --build
```

- Сайт: http://localhost:8020
- Админка: http://localhost:8020/admin/ (логин/пароль — `DJANGO_SUPERUSER_*` в `.env`)

При первом старте данные из резюме загружаются автоматически (`seed_resume`).
Перезалить заново: `docker compose exec web python manage.py seed_resume --force`.

## Страницы

| URL | Что там |
|---|---|
| `/` | Главная: о себе, навыки, опыт (таймлайн), проекты, достижения, блог |
| `/resume/` | Резюме для печати; кнопка «Сохранить в PDF» |
| `/projects/` | Проекты (задача → решение → результат) |
| `/achievements/` | Курсы, сертификаты, награды, выступления — с фильтром по типу |
| `/blog/` | Блог: теги, поиск, RSS (`/blog/feed/`) |
| `/sitemap.xml` | Карта сайта для поисковиков |

## Как добавить курс / сертификат

Админка → «Достижения и курсы» → «Добавить»: тип, название, платформа, дата,
ссылка для проверки, ID, картинка или PDF. Запись сразу появляется на сайте и в резюме.

## Изменение моделей

```bash
docker compose run --rm --no-deps --entrypoint "" \
  -v "$PWD/portfolio/migrations:/app/portfolio/migrations" -u "$(id -u)" \
  web python manage.py makemigrations portfolio
docker compose up -d --build
```

## Бэкап

```bash
docker compose exec db pg_dump -U portfolio portfolio > backup.sql
```
Загруженные файлы лежат в volume `sardor-portfolio_media`.
