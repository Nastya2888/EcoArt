# EcoArt / ЭкоПиксель — галерея (не конкурс)

Конкурсный сайт лежит отдельно: https://github.com/Nastya2888/EcoPixel

Этот проект — та же платформа (редактор + галерея), без победителей и дедлайнов.

## Как смотреть изменения (бесплатно)

На своём компьютере — это самый быстрый способ увидеть правки сразу:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/

После `git push` сайт в интернете обновится только когда хостинг пересоберёт проект (обычно 1–3 минуты). Локальный сервер для правок удобнее.

## Хостинг

### 1) Сначала попробуйте Railway Free — $0

В Railway ещё есть **Free**: без карты, ~$5 ресурсов в месяц, сайт **засыпает**, если никто не заходит.

1. Новый аккаунт Railway (не старый, где кончился доступ).
2. New Project → Deploy from GitHub → репозиторий **EcoArt**.
3. Add PostgreSQL.
4. Variables:
   - `DATABASE_URL` = `${{Postgres.DATABASE_URL}}`
   - `DJANGO_SECRET_KEY` = длинная случайная строка
   - `DJANGO_DEBUG` = `False`
   - `DJANGO_ALLOWED_HOSTS` = ваш `*.up.railway.app`
   - `DJANGO_CSRF_TRUSTED_ORIGINS` = `https://ваш-домен.up.railway.app`
5. Deploy.

Если Free не даёт задеплоить Django+Postgres (лимиты, sleep, отказ) — платите **Hobby**.

### 2) Если платить — берите Railway Hobby за $5/мес

Это лучший вариант именно для этого проекта: уже есть `Procfile`, `nixpacks.toml`, `start.sh`.

- **$5/месяц** включает $5 ресурсов.
- Сайт не засыпает.
- Postgres в том же проекте.
- Деплой с GitHub как раньше.

Не берите Pro ($20) — для галереи не нужно.

### 3) Альтернатива: Render

Если Railway Free не пускает и Hobby неудобен: Render Web Service + Postgres. Обычно дороже или с холодным стартом. Railway Hobby проще, потому что пайплайн уже готов.

## Проверка перед деплоем

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py check --deploy
python manage.py test
```
