# 4. Bosqichma-bosqich Ish Rejasi (Roadmap)

Tasdiqlashingizdan so'ng loyihani quyidagi tartibda quramiz:

### 1-bosqich: Asos, `uv` va Docker (Infrastructure)
- `uv` orqali `pyproject.toml` va `uv.lock` yaratish.
- `Dockerfile`, `docker-compose.yml`, `entrypoint.sh` ni `uv` asosida sozlash.
- Django loyihasini (`config/`) yaratish va PostgreSQL + ko'p tillilik (`uz`, `en`, `ru`) sozlamalarini ulash.

### 2-bosqich: Modellar va Admin Panel
- `core`, `portfolio`, `blog`, `contact` ilovalarini yaratish.
- Barcha modellarni yozish, migratsiyalarni yaratish (`makemigrations`).
- Django Admin panelini qulay va chiroyli qilib sozlash (`list_display`, `search_fields`, `prepopulated_fields`).

### 3-bosqich: Backend Logika (Views & URLs)
- Bosh sahifa, About/CV, Portfolio (ro'yxat + detail), Blog (ro'yxat + filter + detail), Contact (forma + Telegram xabarnoma) view'larini yozish.
- Ko'p tilli URL marshrutlarini (`i18n_patterns`) sozlash.

### 4-bosqich: Frontend (Tailwind CSS Shablonlar)
- Zamonaviy, mobil qurilmalarga mos (responsive) `base.html` va barcha sahifa shablonlarini yaratish.
- Til almashtirgich (`UZ | EN | RU`) va Dark/Light rejim (agar xohlasangiz) qo'shish.
- Tarjima fayllarini (`django.po`) tayyorlash.

### 5-bosqich: Tekshirish va Ishga tushirish
- Unit testlar yozish va tekshirish.
- Docker Compose (`docker compose up --build`) orqali PostgreSQL + Django'ni ishga tushirish.
- Boshlang'ich test ma'lumotlari (yoki superuser yaratish yo'riqnomasi) bilan topshirish.
