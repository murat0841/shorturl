# 🚀 Deployment Rehberi - Adım Adım

Bu rehber, URL Kısaltıcı uygulamasını Render üzerinde canlı yayınlamak için adım adım talimatları içerir.

## Özet

- **Veritabanı**: Neon PostgreSQL (ücretsiz)
- **Sunucu**: Render (ücretsiz Web Service)
- **Domain**: Özel domain (opsiyonel)
- **SSL**: Otomatik (ücretsiz)

## 📋 Ön Gereksinimler

- [ ] GitHub hesabı
- [ ] Neon.tech hesabı
- [ ] Render.com hesabı
- [ ] Local ortamda test edilmiş uygulama
- [ ] `.gitignore` içinde `.env` var

## Adım 1: Neon PostgreSQL Veritabanı Kurulumu

### 1.1 Neon Hesabı Oluştur

1. https://neon.tech adresine git
2. "Sign Up" butonuna tıkla
3. GitHub ile bağlan (önerilir):
   - "Continue with GitHub" seçeneğini tıkla
   - GitHub izinlerini onayla

### 1.2 Yeni Proje Oluştur

1. Neon dashboard'a giriş yap
2. "New Project" butonuna tıkla
3. Proje ayarları:

```
Project Name: shorturl
Database Name: shorturl
Password: (otomatik güçlü şifre)
Region: eu-central-1 (Avrupa) veya en yakını
```

4. "Create project" butonuna tıkla
5. Proje oluşturulana kadar bekle (1-2 dakika)

### 1.3 Connection String'i Al

1. Proje açılmış halde, sağ tarafta "Connection string" bölümü
2. "Pooled connection" seçeneğini seç
3. Format:
   ```
   postgresql://username:password@host:5432/shorturl?sslmode=require
   ```

4. Tüm string'i **KOPYALA**

### 1.4 Neon Bağlantısını Test Et

Local ortamda test et:

```bash
# .env dosyasını güncelle
DATABASE_URL=postgresql://...  # Neon string'ini yapıştır

# Uygulamayı çalıştır
python app.py

# Test et:
# http://localhost:5000/login adresine git
# Veritabanı bağlı olup olmadığını kontrol et
```

✅ Başarıysa devam et, ❌ Hata varsa connection string'i kontrol et

## Adım 2: GitHub Repository Hazırla

### 2.1 Local Repository Oluştur

```bash
cd shorturl

# Git repository'sini başlat
git init

# .gitignore'da .env var mı kontrol et
echo ".env" >> .gitignore

# Tüm dosyaları stage et
git add .

# İlk commit
git commit -m "Initial commit: URL Shortener App"

# Main branch'ine geç
git branch -M main
```

### 2.2 GitHub'da Repository Oluştur

1. https://github.com/new adresine git
2. Repository adı: `shorturl`
3. Açıklama: `Professional URL Shortener System`
4. Public veya Private seç
5. "Create repository" butonuna tıkla

### 2.3 Local Repository'yi GitHub'a Push Et

```bash
# GitHub origin ekle (komutları GitHub sayfasında göreceksin)
git remote add origin https://github.com/yourusername/shorturl.git

# Main branch'ine push et
git push -u origin main

# Kontrol et: GitHub sayfasında dosyalar görsünür mü?
```

✅ GitHub'da dosyalar görünüyorsa başarılı

## Adım 3: Render Web Service Oluştur

### 3.1 Render'a Git

1. https://render.com adresine git
2. Sağ üst: "Sign Up" veya "Log In"
3. GitHub hesabı ile giriş yap (önerilir)

### 3.2 New Web Service Oluştur

1. Render dashboard'da "New Web Service" butonuna tıkla
2. GitHub repository'ni bağla:
   - Sağ tarraftaki "Select a repository" bölümüne tıkla
   - İzinleri onayla
   - `shorturl` repository'sini seç

### 3.3 Web Service Ayarlarını Yap

Formu doldur:

```
Name: shorturl
Environment: Python 3
Region: Choose Closest To You (Avrupa'ya yakınsa eu-north-1)
Branch: main
Runtime: Python 3.10
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
Plan: Free (veya Starter Pro)
```

**Önemli**: Build ve Start komutlarının tam doğru olduğunu kontrol et!

### 3.4 Environment Variables Ekle

Formu göndermeden önce, "Advanced" bölümüne git:

1. "Add Environment Variable" butonuna tıkla
2. Aşağıdaki değişkenleri ekle:

```
KEY: SECRET_KEY
VALUE: generate-a-secure-random-key-like-this-abc123xyz789

KEY: ADMIN_USERNAME
VALUE: admin

KEY: ADMIN_PASSWORD
VALUE: your-very-secure-password-change-this

KEY: DATABASE_URL
VALUE: postgresql://username:password@host:5432/shorturl?sslmode=require
# (Bu değeri Neon'dan kopyala)

KEY: FLASK_ENV
VALUE: production

KEY: PORT
VALUE: 5000
```

**✅ Kontrol**: Tüm 6 variable set mi?

### 3.5 Deploy Et

1. "Create Web Service" butonuna tıkla
2. Deploy işlemi başlayacak
3. Render dashboard'da log'ları gözle:

```
Build log:
- pip install -r requirements.txt (başarılı mı?)
- Hata yok mu?

Deploy log:
- gunicorn app:app başladı mı?
```

Tamamlanırken 2-3 dakika sürebilir.

## Adım 4: İlk Yayın Testi

### 4.1 Render'a Erişim

1. Deploy tamamlandığında, Render size `https://shorturl.onrender.com` URL'sini verir
2. Browser'da aç: https://shorturl.onrender.com
3. Sayfa yüklendiğinde birkaç saniye BEKLE (ücretsiz plan uyku modundan çıkıyor)

### 4.2 Giriş Testi

```
URL: https://shorturl.onrender.com/login
Kullanıcı Adı: admin
Şifre: your-very-secure-password
```

✅ Dashboard açıldıysa başarılı!

### 4.3 Link Oluşturma Testi

1. Dashboard'da "Yeni Link" butonuna tıkla
2. Örnek link oluştur:
   - Başlık: "Google"
   - URL: "https://www.google.com"
   - Kod: "google" (veya otomatik)
3. Oluştur

✅ Başarı mesajı görsünür

### 4.4 Yönlendirme Testi

1. Yaratılan kısa URL'yi kopyala: `https://shorturl.onrender.com/google`
2. New tab'da aç
3. Otomatik olarak Google'a yönlendir

✅ Redirect çalışıyor!

## Adım 5: Özel Domain Bağla (Opsiyonel)

### 5.1 Domain Satın Al

Seçenekler:
- GoDaddy (godaddy.com)
- Namecheap (namecheap.com)
- Cloudflare (cloudflare.com)
- Bunlar daha ucuz

Örnek fiyat: $3-5 yıllık

### 5.2 Render'da Custom Domain Ekle

1. Render dashboard'da web service'i aç
2. Settings bölümüne git
3. "Custom Domains" bölümünü bul
4. "Add Custom Domain" butonuna tıkla
5. Domain adını gir: `kisaurl.com` (örnek)
6. "Add" butonuna tıkla

### 5.3 DNS Ayarlarını Yap

Domain sağlayıcısının DNS paneline git.

**CNAME Kaydı Ekle:**

```
Name: @ (veya boş bırak)
Type: CNAME
Value: shorturl.onrender.com
TTL: 3600 (veya 600)
```

**A Kaydı Alternatifi:**

Render size IP adresi verebilir:
```
Name: @
Type: A
Value: [Render'ın IP adresi]
TTL: 600
```

### 5.4 SSL Sertifikası Bekle

- DNS yayılması: 5-48 saat
- SSL aktif olması: otomatik
- Tamamlandığında `https://kisaurl.com` erişebilir

## Adım 6: Monitoring ve Bakım

### 6.1 Render Logs'u İzle

```
Render dashboard:
1. Web service'i aç
2. "Logs" bölümü
3. Hatalar, warnings görsün
```

### 6.2 Neon Database'i Yönet

```
Neon dashboard:
1. Project açılı
2. SQL Editor ile sorgu çalıştırabilir
3. Usage bölümüyle veri kullanımı görsün
```

### 6.3 Backup Stratejisi

Her ay:
1. Neon'da database export et
2. Local'de sakla

```bash
# SQL dump al
pg_dump postgresql://user:password@host/shorturl > backup.sql

# Güvenli bir yere kopyala
```

## Adım 7: Prodüksiyon İyileştirmeleri

### 7.1 Security Headers Ekle

app.py dosyasında ekle:

```python
@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response
```

### 7.2 Rate Limiting Ekle

requirements.txt'e ekle:
```
Flask-Limiter==3.3.1
```

app.py'ye ekle:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/<code>')
@limiter.limit("10 per minute")
def redirect_to_url(code):
    # ...
```

### 7.3 Logging Ekle

app.py'ye ekle:
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('app.log', 'a', 1 * 1024 * 1024, 10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'))
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('URL Shortener startup')
```

## Adım 8: Sorun Giderme

### Sorunu: "Database connection refused"

**Çözüm:**
1. Neon connection string'i kontrol et
2. Render'da DATABASE_URL doğru mu?
3. Neon'da database var mı?

### Sorunu: "Gunicorn failed to start"

**Çözüm:**
1. Render logs'u kontrol et
2. app.py'de syntax hatası var mı?
3. requirements.txt'de tüm paketler var mı?

### Sorunu: "Custom domain SSL error"

**Çözüm:**
1. DNS yayılmasını bekle (48 saat)
2. Render'a git > web service > SSL seç > "Renew" dene
3. 30 dakika sonra yeniden dene

### Sorunu: "Application sleeping"

**Normal davranış!**
- Ücretsiz plan 15 dakika inaktiflikte uyur
- İlk tıklamada 5-30 saniye gecikme olabilir
- Pro plan subscribe etmek çözüm

## Adım 9: Continuous Deployment

### 9.1 Otomatik Deploy Ayarla

```bash
# GitHub'a commit et
git add .
git commit -m "New feature: Add logging"

# Push et
git push origin main

# Render otomatik deploy eder (2-3 dakika)
```

### 9.2 Deploy Test

1. Local'de değişiklik yap
2. GitHub'a push et
3. Render dashboard'da "Deployments" seç
4. Yeni deployment başladı mı?

## Adım 10: İstatistik Tracking

Opsiyonel olarak Google Analytics ekle:

1. Google Analytics account oluştur
2. Measurement ID al
3. Base template'e ekle:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

## ✅ Deployment Checklist

- [ ] Neon veritabanı oluşturuldu
- [ ] Connection string alındı
- [ ] GitHub repository oluşturuldu
- [ ] Local .env ve requirements.txt doğru
- [ ] GitHub'a push edildi
- [ ] Render web service oluşturuldu
- [ ] Environment variables set edildi
- [ ] Render deployment başarılı
- [ ] Login çalışıyor
- [ ] Link oluşturma çalışıyor
- [ ] Yönlendirme çalışıyor
- [ ] Dashboard veriler görsünür
- [ ] Özel domain bağlandı (opsiyonel)
- [ ] SSL aktif
- [ ] Monitoring ayarlandı

Tüm kontroller ✅ ise, canlı yayın tamamlandı! 🎉

---

## Ek Bilgiler

### Neon Limits (Ücretsiz Plan)

- 10 GB storage
- 1 GiB RAM
- Unlimited connections (pooled)
- 3 adet "branch" (production, staging, dev)

### Render Limits (Ücretsiz Plan)

- 0.5 GB RAM
- Shared CPU
- 100 GB outbound bandwidth/month
- 15 dakika inactivity = sleep
- Kaldırılmasa 90 gün sonra silinir

### Maliyet

- **Neon**: Ücretsiz → Pro $15+/ay
- **Render**: Ücretsiz → Pro $7+/ay
- **Domain**: $3-10/yıl
- **Toplam**: ~$20-30/yıl veya $50+/ay (Pro)

---

İyi yayınlar! 🚀
