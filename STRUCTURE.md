# 📁 Proje Dosya Yapısı

URL Kısaltıcı projesinin tüm dosyalarının açıklaması.

## Proje Kökü

```
shorturl/
├── README.md                  # Ana dokümantasyon
├── DEPLOYMENT_GUIDE.md        # Adım adım deployment rehberi
├── TEST_SCENARIOS.md          # Test senaryoları ve checklist
├── STRUCTURE.md               # Bu dosya (dosya yapısı)
├── .gitignore                 # Git ignore kuralları
├── Procfile                   # Render deployment dosyası
├── requirements.txt           # Python bağımlılıkları
├── app.py                     # Ana Flask uygulaması (tüm kod)
├── .env.example               # Environment template
│
├── templates/                 # HTML şablonları
│   ├── login.html            # Admin giriş sayfası
│   ├── dashboard.html        # Ana dashboard
│   ├── create_link.html      # Yeni link formu
│   ├── edit_link.html        # Link düzenleme formu
│   ├── stats.html            # İstatistikler sayfası
│   └── error.html            # Hata sayfası
│
└── static/                    # Statik dosyalar
    ├── style.css             # Stil dosyası
    └── script.js             # JavaScript dosyası
```

**Toplam Dosya Sayısı**: 16 dosya

---

## Dosya Ayrıntıları

### 📄 Konfigürasyon Dosyaları

#### `Procfile`
- **Amaç**: Render deployment yapısı
- **İçerik**: `web: gunicorn app:app`
- **Değiştirme**: Render'da kendi command'ı var, bu dosya referans

#### `requirements.txt`
- **Amaç**: Python paketleri
- **Dosyalar**:
  - Flask
  - Flask-SQLAlchemy
  - SQLAlchemy
  - psycopg2-binary (PostgreSQL driver)
  - python-dotenv (Environment variables)
  - Gunicorn (Production server)
  - qrcode (QR kod üretimi)
  - Pillow (Resim işleme)
  - user-agents (User agent parsing)

#### `.env.example`
- **Amaç**: Environment variables template
- **Değişkenler**:
  - `SECRET_KEY`: Flask session encryption
  - `ADMIN_USERNAME`: Admin kullanıcı adı
  - `ADMIN_PASSWORD`: Admin şifre
  - `DATABASE_URL`: PostgreSQL connection
  - `FLASK_ENV`: development/production
  - `PORT`: Uygulama portu

#### `.gitignore`
- **Amaç**: Git'ten dışlanacak dosyalar
- **Dışlananlar**: `.env`, `__pycache__`, `*.db`, `venv/`

---

### 🐍 Python Dosyası

#### `app.py` (Ana Uygulama)

**Boyut**: ~700 satır

**Yapısı**:

1. **Imports** (10 satır)
   - Flask, SQLAlchemy, dotenv vs.

2. **Configuration** (10 satır)
   - Flask app setup
   - Database config
   - Admin credentials

3. **Database Models** (70 satır)
   - `Link` modeli (id, title, code, target_url, is_active, click_count, created_at, updated_at)
   - `Click` modeli (id, link_id, ip_address, user_agent, referrer, device_type, browser, created_at)

4. **Utility Functions** (80 satır)
   - `get_client_ip()`: İstemci IP'sini al
   - `parse_user_agent()`: User agent parsing
   - `is_valid_url()`: URL validation
   - `is_valid_code()`: Kod validation
   - `generate_short_code()`: Rastgele kod üret
   - `get_referrer_domain()`: Referrer analiz

5. **Authentication** (20 satır)
   - `login_required` decorator
   - Session yönetimi

6. **Routes** (300 satır)
   - `/login` (GET/POST)
   - `/logout`
   - `/dashboard`
   - `/create` (GET/POST)
   - `/edit/<id>` (GET/POST)
   - `/delete/<id>` (POST)
   - `/toggle/<id>` (POST)
   - `/<code>` (redirect)
   - `/stats/<id>` (analytics)
   - `/qr/<code>` (QR code)
   - `/api/copy-link/<id>` (JSON API)

7. **Error Handlers** (15 satır)
   - 404 handler
   - 500 handler

8. **Main** (10 satır)
   - Database initialization
   - Flask run

---

### 📄 HTML Templates

#### `login.html`
- **Fonksiyon**: Admin giriş sayfası
- **Özellikler**:
  - Gradient background
  - Form validation
  - Flash messages
  - Responsive design
- **İçerir**: Username, Password input

#### `dashboard.html`
- **Fonksiyon**: Ana yönetim paneli
- **Özellikler**:
  - KPI kartları (4 tane)
  - Responsive navbar
  - Tablo görünümleri
- **Bölümler**:
  - En Çok Tıklanan 5 Link
  - Son 10 Tıklama
  - Son Oluşturulan 10 Link
  - Tüm Linkler (sayfalanmış)

#### `create_link.html`
- **Fonksiyon**: Yeni link oluşturma formu
- **Form Alanları**:
  - Başlık
  - Uzun URL
  - Özel Kısa Kod (opsiyonel)
- **Özellikler**:
  - URL preview
  - Inline validation
  - Helpful hints

#### `edit_link.html`
- **Fonksiyon**: Var olan link düzenleme
- **Özellikler**:
  - Link info card
  - Checkbox for active/inactive
  - Pre-filled form
  - Current stats display

#### `stats.html`
- **Fonksiyon**: Detaylı istatistikler
- **Özellikler**:
  - Chart.js grafikler
  - 4 tablo
  - Cihaz dağılımı (doughnut chart)
  - Günlere göre (line chart)
  - Referrer bar chart
  - IP, Tarayıcı listesi

#### `error.html`
- **Fonksiyon**: Hata sayfası
- **Durum Kodları**:
  - 404 (Bulunamadı)
  - 403 (Erişim Reddedildi)
  - 500 (Sunucu Hatası)
- **Özellikler**: Geri dön butonu

---

### 🎨 CSS/JS Files

#### `style.css`
- **Boyut**: ~100 satır
- **Kapsamı**:
  - Base styles (*, body, a)
  - Typography (h1-h6, p)
  - Form elements
  - Buttons
  - Utility classes (mt, mb, p)
  - Media queries (responsive)
  - Scrollbar styling

#### `script.js`
- **Boyut**: ~200 satır
- **Fonksiyonları**:
  - `showNotification()`: Toast notifications
  - `copyToClipboard()`: URL kopyala
  - `formatDate()`: Tarih formatla
  - `debounce()`: Debounce utility
  - `apiCall()`: Fetch wrapper
  - `isValidUrl()`: URL doğrulama
  - `isValidCode()`: Kod doğrulama
  - `downloadQRCode()`: QR indirme
  - `confirmDelete()`: Delete onay
  - `initTooltips()`: Tooltip setup

---

### 📚 Dokümantasyon Dosyaları

#### `README.md`
- **İçerik**: Tam dokümantasyon
- **Bölümler**:
  - Özellikler
  - Teknolojiler
  - Sistem gereksinimleri
  - Local kurulum (7 adım)
  - Neon kurulum
  - Render deployment
  - Özel domain
  - Güvenlik
  - Troubleshooting
  - Proje yapısı
  - Lisans

#### `DEPLOYMENT_GUIDE.md`
- **İçerik**: Adım adım yayınlama
- **Adımlar**: 10 adet
  1. Neon setup
  2. GitHub repository
  3. Render web service
  4. İlk test
  5. Özel domain
  6. Monitoring
  7. Production iyileştirmeler
  8. Sorun giderme
  9. Continuous deployment
  10. Analytics

#### `TEST_SCENARIOS.md`
- **İçerik**: Comprehensive test plan
- **Test Sayısı**: 40+
- **Kategoriler**:
  - Setup tests
  - Authentication tests
  - Link CRUD tests
  - Redirect tests
  - Dashboard tests
  - Stats tests
  - QR tests
  - Security tests
  - Production tests
  - Performance tests
  - Responsive tests
  - Browser tests

---

## Dosya Boyutları

| Dosya | Satır | Boyut |
|-------|-------|-------|
| app.py | ~700 | 28 KB |
| templates/dashboard.html | ~350 | 18 KB |
| templates/stats.html | ~350 | 20 KB |
| templates/create_link.html | ~150 | 8 KB |
| templates/edit_link.html | ~180 | 9 KB |
| templates/login.html | ~100 | 5 KB |
| templates/error.html | ~80 | 4 KB |
| static/script.js | ~200 | 7 KB |
| static/style.css | ~100 | 3 KB |
| README.md | ~400 | 12 KB |
| DEPLOYMENT_GUIDE.md | ~500 | 15 KB |
| TEST_SCENARIOS.md | ~800 | 22 KB |
| requirements.txt | ~10 | 0.3 KB |
| .env.example | ~6 | 0.2 KB |
| Procfile | ~1 | 0.02 KB |
| .gitignore | ~20 | 0.5 KB |
| **TOPLAM** | **~4.700** | **~170 KB** |

---

## Bağımlılık Grafı

```
requests:
├── login → session → dashboard
├── dashboard → create/edit/delete
├── /<code> → Click records
└── /stats → analytics

database:
├── Link model
│   ├── clicks (relationship)
│   ├── click_count
│   └── created_at
└── Click model
    ├── link_id (FK)
    ├── device_type
    ├── browser
    └── created_at

utilities:
├── is_valid_url()
├── is_valid_code()
├── generate_short_code()
├── parse_user_agent()
└── get_client_ip()
```

---

## Veritabanı Schema

```sql
-- Link Tablosu
CREATE TABLE links (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    target_url VARCHAR(2000) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    click_count INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);

-- Click Tablosu
CREATE TABLE clicks (
    id INTEGER PRIMARY KEY,
    link_id INTEGER NOT NULL (FK to links.id),
    ip_address VARCHAR(45),
    user_agent VARCHAR(500),
    referrer VARCHAR(500),
    device_type VARCHAR(20),
    browser VARCHAR(100),
    created_at DATETIME DEFAULT NOW()
);
```

---

## Environment Variables

```env
# Flask
SECRET_KEY                    # Session encryption key
FLASK_ENV                     # development/production
PORT                          # Application port (default: 5000)

# Admin
ADMIN_USERNAME                # Admin login username
ADMIN_PASSWORD                # Admin login password

# Database
DATABASE_URL                  # PostgreSQL connection string
                              # Format: postgresql://user:pass@host/db?sslmode=require
```

---

## Routes Map

```
GET  /                         → Redirect to /login or /dashboard
GET  /login                    → Login page
POST /login                    → Process login
GET  /logout                   → Process logout

GET  /dashboard                → Admin dashboard (protected)
GET  /create                   → Create link form (protected)
POST /create                   → Create link (protected)

GET  /links                    → List all links (protected)
GET  /edit/<id>                → Edit link form (protected)
POST /edit/<id>                → Process edit (protected)
POST /delete/<id>              → Delete link (protected)
POST /toggle/<id>              → Toggle active/inactive (protected)

GET  /<code>                   → Redirect to target URL
GET  /stats/<id>               → Link statistics (protected)
GET  /qr/<code>                → Download QR code

GET  /api/copy-link/<id>       → JSON API (protected)

404  *                         → Error page
500  *                         → Error page
```

---

## Kullanılan Teknolojiler (Version)

```
Python              3.8+
Flask               2.3.3
SQLAlchemy          2.0.21
Flask-SQLAlchemy    3.0.5
psycopg2-binary     2.9.9
python-dotenv       1.0.0
Gunicorn            21.2.0
qrcode              7.4.2
Pillow              10.0.0
user-agents         2.2.0
Werkzeug            2.3.7

JavaScript          (vanilla, no frameworks)
HTML5               -
CSS3                -
Chart.js            (CDN)
```

---

## Güvenlik Özellikleri

| Özellik | Yöntemi |
|---------|---------|
| SQL Injection | SQLAlchemy ORM |
| Password Storage | Plain text (env) - Production'da hash yapılmalı |
| Session | Flask sessions + SECRET_KEY |
| CSRF | Flask built-in (implicit) |
| XSS | Jinja2 auto-escape |
| HTTPS | Render + SSL |
| Debug Mode | OFF production'da |
| ENV Variables | .env file, .gitignore |

---

## Performance Özellikleri

| Özellik | Değer |
|---------|-------|
| Database Indexes | Link.code (unique), Click.link_id (FK) |
| Query Optimization | Lazy loading used |
| Pagination | 20 items per page |
| Image Optimization | PIL for QR (PNG) |
| Caching | None (simple setup) |
| CDN | Chart.js from CDN |

---

## Production Checklist

- [ ] `.env` dosyası kopyalandı ve güncellendi
- [ ] `requirements.txt` kontrol edildi
- [ ] `app.py` syntax hatası yok
- [ ] Database migration test edildi
- [ ] Login test edildi
- [ ] Link CRUD test edildi
- [ ] Redirect test edildi
- [ ] QR kod test edildi
- [ ] GitHub push edildi
- [ ] Render deployment başarılı
- [ ] Neon database bağlı
- [ ] Environment variables set edildi
- [ ] Logs kontrol edildi
- [ ] Özel domain (opsiyonel) bağlandı
- [ ] SSL aktif
- [ ] Performance test edildi

---

## Gelecek İyileştirmeler

1. **Rate Limiting**: Flask-Limiter ekle
2. **Caching**: Redis cache
3. **API Documentation**: Swagger/OpenAPI
4. **Admin Users**: Multiple admin support
5. **Webhook**: Integration hooks
6. **Batch Operations**: CSV import/export
7. **Advanced Analytics**: Daily/monthly stats
8. **Link Expiration**: Auto-deactivate after date
9. **Password Protection**: Per-link passwords
10. **Categories**: Link categorization

---

**Son Güncelleme**: Ocak 2026  
**Versiyon**: 1.0.0  
**Hazırlayan**: URL Shortener Team
