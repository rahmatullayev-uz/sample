# 1. Loyiha Qamrovi (Nimalar bo'ladi va nimalar yo'q)

Ushbu hujjat shaxsiy sayt (`rahmatullayev`) loyihasini boshlashdan oldin funksional chegaralarni kelishib olish uchun tuzildi.

---

## ✅ Nimalar BO'LADI (MVP — Asosiy versiya)

### 1. Bosh sahifa (`Home`)
- Qisqacha tanishtiruv (Hero bo'limi): ism, kasb/yo'nalish, qisqa bio, asosiy tugmalar (Portfolio va Aloqa).
- Tanlangan (Featured) loyihalar ro'yxati (3–4 ta).
- Oxirgi blog maqolalari (3 ta).
- Asosiy texnologiyalar / ko'nikmalar (Skills) ko'rinishi.

### 2. Men haqimda va Rezyume (`About & CV`)
- Batafsil tarjimai hol.
- Texnik ko'nikmalar (guruhlangan holda: Backend, Frontend, DevOps/Tools).
- Ish tajribasi (Experience timeline) va Ta'lim (Education).
- PDF formatdagi rezyumeni (CV) admin paneldan yuklash va saytdan yuklab olish tugmasi.

### 3. Portfolio va Loyihalar (`Portfolio`)
- Loyihalar ro'yxati (kategoriya bo'yicha filter bilan).
- Har bir loyiha uchun alohida sahifa: rasm, tavsif, ishlatilgan texnologiyalar, **Live Demo** va **GitHub** havolalari.

### 4. Blog / Maqolalar (`Blog`)
- Maqolalar ro'yxati (teg bo'yicha filter va qidiruv).
- Maqola ichki sahifasi: rasm, matn, o'qish vaqti, ko'rishlar soni, sana va teglar.
- Maqolalarni qoralama (`draft`) yoki nashr (`published`) holatida saqlash.

### 5. Aloqa (`Contact`)
- Aloqa formasi: Ism, Email, Mavzu, Xabar.
- Xabarlar PostgreSQL bazasiga saqlanadi va Django Admin'da ko'rinadi.
- Ixtiyoriy: Yangi xabar kelganda **Telegram bot** orqali sizga darhol bildirishnoma yuborish (`.env` orqali yoqiladi).

### 6. Ko'p tillilik (`O'zbek / Ingliz / Rus`)
- URL prefikslari orqali (`/uz/`, `/en/`, `/ru/`).
- Statik matnlar (tugmalar, menyu) Django `i18n` orqali.
- Dinamik kontent (loyihalar, maqolalar, bio) har bir til uchun alohida maydonlar (`_uz`, `_en`, `_ru`) orqali.

### 7. Boshqaruv paneli (`Django Admin`)
- Barcha ma'lumotlarni (loyiha, maqola, CV, tajriba, xabarlar) kod yozmasdan boshqarish.

---

## ❌ Hozircha NIMALAR BO'LMAYDI (2-bosqichga qoldiriladi)

Loyihani ortiqcha murakkablashtirmaslik va tezroq ishga tushirish uchun quyidagilar 1-bosqichda kiritilmaydi:
- **Foydalanuvchi ro'yxatdan o'tishi / Login (Auth)** — saytga kiruvchilar uchun akkaunt ochish shart emas, faqat admin panel bo'ladi.
- **Maqolalarga izoh (Comments) va Like tizimi** — spam va moderatsiya talab qiladi, kerak bo'lsa keyinroq qo'shiladi.
- **Alohida SPA Frontend (React / Next.js / Vue)** — kelishilganidek Django Templates + Tailwind CSS ishlatiladi (SEO uchun ham juda qulay).
- **To'lov tizimlari (Click / Payme / Stripe)** — shaxsiy saytda hozircha ehtiyoj yo'q.
- **Murakkab CI/CD va Kubernetes** — hozircha `Docker` + `Docker Compose` yetarli.

---

## 💡 Mening Maslahatlarim

1. **Markdown qo'llab-quvvatlash (Blog uchun):** Blog maqolalarini oddiy matn emas, Markdown formatida yozish imkonini qo'shsak, kod bloklari (syntax highlighting) va sarlavhalar juda chiroyli chiqadi.
2. **Dark / Light rejim:** Tailwind CSS bilan tungi/kunduzgi rejimni (Dark Mode) boshidanoq qo'shib ketsak, dasturchi portfoliosi uchun juda zamonaviy ko'rinadi.
3. **Tezlik va SEO:** Har bir sahifa uchun `meta title` va `meta description` qo'shish Google qidiruvida saytingizni yaxshi ko'rsatadi.
4. **Hozirgi fayllar haqida:** Boya boshlang'ich fayllardan 6 tasi (`Dockerfile`, `requirements.txt`, `.env` va h.k.) yaratilib ulgurgan — ularni ham kelishuvdan so'ng yakuniy arxitekturaga moslab ko'rib chiqamiz.
