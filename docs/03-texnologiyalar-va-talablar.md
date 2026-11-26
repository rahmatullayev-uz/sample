# 3. Texnologiyalar, Talablar va Tavsiyalar

## 🛠️ Texnologik Stek

| Yo'nalish | Texnologiya | Sababi |
| :--- | :--- | :--- |
| **Dasturlash tili** | Python 3.13 | Eng yangi, tez va barqaror versiya |
| **Backend Framework** | Django 5.x | Tayyor Admin panel, ORM, i18n, xavfsizlik |
| **Ma'lumotlar bazasi** | PostgreSQL 16 (Alpine) | Ishonchli, tez, Dockerda yengil |
| **Frontend** | Django Templates + Tailwind CSS | Tez yoziladi, SEO uchun ideal, ortiqcha build jarayonisiz |
| **Paket menejeri** | `uv` | Juda tez, `pyproject.toml` va `uv.lock` bilan aniq bog'liqliklar |
| **Konteynerizatsiya** | Docker & Docker Compose | Har qanday kompyuter va serverda bir xil ishlaydi |
| **Statik fayllar** | WhiteNoise | Nginx bo'lmagan holatda ham statiklarni tez uzatadi |
| **WSGI Server** | Gunicorn | Production muhitida Django'ni ishlatish uchun |

---

## 📦 Python Kutubxonalari (`pyproject.toml` — `uv` orqali)

- `Django>=5.1,<6.0` — Asosiy framework
- `psycopg[binary]>=3.2` — PostgreSQL bilan ishlash uchun zamonaviy drayver
- `python-dotenv` — `.env` fayldan maxfiy kalitlarni o'qish
- `Pillow` — Rasm yuklash va qayta ishlash (`ImageField` uchun shart)
- `whitenoise` — Statik fayllarni serve qilish
- `gunicorn` — Production server
- `requests` — Aloqa formasidan Telegram botga xabar yuborish (ixtiyoriy)
- *(Tavsiya)* `markdown` — Blog maqolalarini chiroyli formatlash uchun

---

## ⚙️ Muhim Muhit O'zgaruvchilari (`.env`)

Loyiha maxfiy ma'lumotlarni kod ichida saqlamaslik uchun `.env` dan foydalanadi:
- `DEBUG` (`True` lokalda, `False` serverda)
- `SECRET_KEY` (Django xavfsizlik kaliti)
- `ALLOWED_HOSTS` (Ruxsat etilgan domenlar)
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (Aloqa xabarlari uchun, ixtiyoriy)

---

## 🔒 Xavfsizlik va Sifat Tavsiyalari

1. **Docker Desktop:** Kompyuteringizda Docker o'rnatilgan (`29.8.0`), lekin hozir **Docker Desktop** ishga tushirilmagan ko'rinadi (`docker info` ulana olmadi). Konteynerlarni ko'tarish uchun Docker Desktop'ni yoqib qo'yish kerak bo'ladi.
2. **Git:** Hozir `rahmatullayev` papkasida alohida `.git` yo'q (yuqori papkada git bor ekan). Loyiha toza bo'lishi uchun `rahmatullayev` ichida alohida `git init` qilishni maslahat beraman.
3. **Admin URL:** Production'da `/admin/` manzilini boshqa nomga o'zgartirish (masalan, `.env` orqali) xavfsizlikni oshiradi.
4. **Media zaxira:** `media_volume` va `postgres_data` Docker volume'lari ma'lumotlar o'chib ketmasligini ta'minlaydi.
