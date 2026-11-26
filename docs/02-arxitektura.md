# 2. Loyiha Arxitekturasi

## 🏗️ Umumiy Arxitektura

Loyiha **Monolitik Django** arxitekturasida quriladi va **Docker Compose** orqali konteynerlarda ishlaydi:

```
[ Foydalanuvchi / Brauzer ]
           │
           ▼
[ Django Web (Gunicorn / Runserver) + WhiteNoise (Static) ]
           │
           ├──► [ PostgreSQL 16 ] (Ma'lumotlar bazasi)
           ├──► [ Media Volume ]  (Yuklangan rasmlar, CV PDF)
           └──► [ Telegram Bot API ] (Ixtiyoriy: Aloqa xabarlari)
```

*(Production serverga chiqarganda oldiga **Nginx** reverse proxy qo'yiladi, SSL/HTTPS uchun Certbot ishlatiladi.)*

---

## 📁 Papka Tuzilishi

```text
rahmatullayev/
├── config/                 # Django asosiy sozlamalari
│   ├── settings.py         # Barcha sozlamalar (.env dan o'qiydi)
│   ├── urls.py             # i18n_patterns va asosiy URL marshrutlari
│   ├── wsgi.py
│   └── asgi.py
├── apps/                   # Modulli Django ilovalari
│   ├── core/               # Bosh sahifa, About/CV, Profil, Ko'nikmalar, Tajriba
│   ├── portfolio/          # Loyihalar va kategoriyalar
│   ├── blog/               # Maqolalar va teglar
│   └── contact/            # Aloqa formasi va Telegram xabarnoma
├── templates/              # HTML shablonlar (Tailwind CSS)
│   ├── base.html           # Umumiy shablon (Navbar, Footer, Til almashtirgich)
│   ├── core/
│   ├── portfolio/
│   ├── blog/
│   └── contact/
├── static/                 # O'zimizning CSS, JS, ikonka va rasmlar
├── media/                  # Admin orqali yuklanadigan fayllar (avatar, PDF, rasm)
├── locale/                 # Tarjima fayllari (uz, en, ru uchun .po/.mo)
├── docs/                   # Loyiha hujjatlari (shu fayllar)
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── requirements.txt
└── .env
```

---

## 🗄️ Ma'lumotlar Bazasi Modellari (PostgreSQL)

### `apps.core`
- **SiteProfile** (shaxsiy ma'lumotlar): `full_name`, `role_uz/en/ru`, `bio_uz/en/ru`, `avatar`, `resume_pdf`, `email`, `github_url`, `linkedin_url`, `telegram_url`
- **Skill**: `name`, `category` (Backend, Frontend, DevOps, Database), `level` (1-100%), `order`
- **Experience**: `company`, `position_uz/en/ru`, `description_uz/en/ru`, `start_date`, `end_date`, `is_current`
- **Education**: `institution`, `degree_uz/en/ru`, `start_year`, `end_year`

### `apps.portfolio`
- **Category**: `name_uz/en/ru`, `slug`
- **Project**: `category` (FK), `title_uz/en/ru`, `slug`, `summary_uz/en/ru`, `description_uz/en/ru`, `image`, `tech_stack`, `live_url`, `github_url`, `is_featured`, `order`, `created_at`

### `apps.blog`
- **Tag**: `name`, `slug`
- **Post**: `title_uz/en/ru`, `slug`, `excerpt_uz/en/ru`, `content_uz/en/ru`, `cover_image`, `tags` (M2M), `is_published`, `published_at`, `views_count`, `created_at`, `updated_at`

### `apps.contact`
- **ContactMessage**: `name`, `email`, `subject`, `message`, `is_read`, `created_at`

---

## 🌐 Ko'p tillilik (i18n) Yondashuvi

1. **Interfeys matnlari:** Django'ning standart `{% trans %}` va `gettext` mexanizmi (`locale/uz`, `locale/en`, `locale/ru`).
2. **Bazadagi kontent:** Har bir ko'p tilli modelda `get_localized(field)` metodi bo'ladi. Masalan, hozirgi til `en` bo'lsa `title_en` ni qaytaradi, agar u bo'sh bo'lsa zaxira sifatida `title_uz` ni ko'rsatadi. Bu qo'shimcha og'ir kutubxonalarsiz va migratsiya muammolarisiz ishlaydi.
