# 5. Serverga O'rnatish Qo'llanmasi (AI Agent uchun Avtomatik Deploy)

> **AI Agent uchun ko'rsatma:** Ushbu hujjat loyihani yangi Linux (Ubuntu/Debian) serverga joylashtirish, Docker Compose orqali ishga tushirish, Nginx reverse proxy sozlash, domenni ulash va Let's Encrypt SSL sertifikatini o'rnatish uchun mo'ljallangan. Har bir bosqichni ketma-ket bajaring va tekshiring.

---

## 0. Oldindan Talablar (Serverda tekshirish)

Serverda quyidagilar o'rnatilganligini tekshiring, agar yo'q bo'lsa o'rnating:
- **Docker** va **Docker Compose** (`docker compose version`)
- **Nginx** (`nginx -v`)
- **Certbot** (`certbot --version` va `python3-certbot-nginx`)
- **Domain DNS:** Domen (`example.com` va `www.example.com`) serverning public IP manziliga (`A` record) yo'naltirilgan bo'lishi kerak.

```bash
sudo apt update && sudo apt install -y nginx certbot python3-certbot-nginx ufw
```

---

## 1. `.env` Faylini Production Uchun Sozlash

Loyiha ildizida `.env.example` dan `.env` yarating (yoki mavjud `.env` ni yangilang) va quyidagilarni **albatta** o'zgartiring:

```env
DEBUG=False
SECRET_KEY=<kamida-50-belgili-tasodifiy-kalit-generatsiya-qiling>
ALLOWED_HOSTS=example.com,www.example.com,localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=https://example.com,https://www.example.com

USE_SQLITE=False
POSTGRES_DB=rahmatullayev_db
POSTGRES_USER=rahmatullayev_user
POSTGRES_PASSWORD=<kuchli-tasodifiy-parol>
POSTGRES_HOST=db
POSTGRES_PORT=5432

TELEGRAM_BOT_TOKEN=<ixtiyoriy>
TELEGRAM_CHAT_ID=<ixtiyoriy>
```

> **Eslatma (AI uchun):** `SECRET_KEY` ni Python orqali generatsiya qiling:
> `python3 -c "import secrets; print(secrets.token_urlsafe(50))"`

---

## 2. Docker Compose Orqali Ishga Tushirish

Production rejimida `gunicorn` bilan ishga tushiring:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```
*(Agar alohida `docker-compose.prod.yml` bo'lmasa, `docker-compose.yml` ichidagi `command` gunicorn ekanligini tekshiring va `docker compose up -d --build` bajaring.)*

Konteynerlar holatini va loglarni tekshiring:

```bash
docker compose ps
docker compose logs -f --tail=50 web
```

Migratsiya va tarjimalar `entrypoint.sh` da avtomatik ishlamasa, qo'lda bajaring:

```bash
docker compose exec web uv run python manage.py migrate --noinput
docker compose exec web uv run python manage.py compilemessages
docker compose exec web uv run python manage.py collectstatic --noinput
```

---

## 3. Nginx Reverse Proxy Sozlash

`/etc/nginx/sites-available/rahmatullayev` faylini yarating (`example.com` o'rniga haqiqiy domenni yozing):

```nginx
server {
    listen 80;
    server_name example.com www.example.com;

    client_max_body_size 20M;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /media/ {
        alias /path/to/rahmatullayev/media/;
    }
}
```

Saytni faollashtiring va Nginx ni qayta yuklang:

```bash
sudo ln -sf /etc/nginx/sites-available/rahmatullayev /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

---

## 4. SSL Sertifikat O'rnatish (HTTPS)

Firewall ochiq ekanligini tekshiring:

```bash
sudo ufw allow 'Nginx Full'
```

Certbot orqali SSL sertifikat oling va HTTP -> HTTPS yo'naltirishni yoqing:

```bash
sudo certbot --nginx -d example.com -d www.example.com --non-interactive --agree-tos -m admin@example.com --redirect
```

Avtomatik yangilanishni tekshiring:

```bash
sudo certbot renew --dry-run
```

---

## 5. Yakuniy Tekshiruv va Superuser

1. Admin foydalanuvchi yarating:
   ```bash
   docker compose exec web uv run python manage.py createsuperuser
   ```
2. Saytni tekshiring:
   ```bash
   curl -I https://example.com
   ```
   Natija `200 OK` yoki `/uz/` ga `302 Found` bo'lishi kerak.
