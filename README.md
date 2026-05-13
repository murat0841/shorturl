# 🔗 URL Kısaltıcı - Profesyonel Link Management Sistemi

Modern, profesyonel bir URL kısaltma sistemi. Uzun bağlantılarınızı kısa kodlara dönüştürün, detaylı istatistikler izleyin ve yönetin.

## ✨ Özellikler

- **Admin Panel**: Güvenli giriş sistemi ile korumalı yönetim paneli
- **Link Yönetimi**: Yeni link oluştur, düzenle, pasifleştir, sil
- **Otomatik Kod Üretimi**: İsteğe bağlı olarak otomatik 6 karakterlik kod
- **QR Kod**: Her link için QR kod oluştur ve indir
- **Tıklama İstatistikleri**: Detaylı analitik ve istatistikler
- **Dashboard**: KPI kartları, grafikler, son aktiviteler
- **Cihaz Tespiti**: Mobile, Desktop, Tablet ayrımı
- **Tarayıcı Tespiti**: Tarayıcı bilgileri otomatik tespit
- **Responsive Tasarım**: Mobil uyumlu modern arayüz
- **Production Ready**: Render üzerinde deployment için hazır

## 🛠️ Teknolojiler

- **Backend**: Python 3 + Flask
- **Database**: PostgreSQL (Neon)
- **ORM**: SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **Deployment**: Render
- **Server**: Gunicorn

## 📋 Sistem Gereksinimleri

- Python 3.8+
- PostgreSQL (Neon için ücretsiz)
- Git
- Render hesabı (deployment için)

## 🚀 Local Kurulum

### 1. Repository'yi Clone et

```bash
git clone <your-github-repo-url>
cd shorturl
```

### 2. Virtual Environment Oluştur

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Gerekli Paketleri Yükle

```bash
pip install -r requirements.txt
```

### 4. Environment Değişkenlerini Ayarla

`.env.example` dosyasını `.env` olarak kopyala:

```bash
cp .env.example .env
```

`.env` dosyasını düzenle:

```env
SECRET_KEY=your-very-secure-secret-key-change-this
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your-secure-password
DATABASE_URL=postgresql://user:password@localhost:5432/shorturl
FLASK_ENV=development
PORT=5000
```

### 5. Local PostgreSQL Veritabanı Oluştur (Opsiyonel)

Eğer local PostgreSQL kullanmak istersen:

```bash
psql -U postgres
CREATE DATABASE shorturl;
```

Sonra `.env` dosyasında güncelle:

```env
DATABASE_URL=postgresql://postgres:your-password@localhost:5432/shorturl
```

### 6. Uygulamayı Çalıştır

```bash
python app.py
```

Uygulama `http://localhost:5000` adresinde açılacak.

### 7. Giriş Yap

```
Kullanıcı Adı: admin
Şifre: your-secure-password
```

## 🗄️ Neon PostgreSQL Kurulum

### 1. Neon Hesabı Oluştur

1. https://neon.tech adresine git
2. "Sign Up" butonuna tıkla
3. GitHub, Google veya email ile kayıt ol

### 2. Yeni Proje Oluştur

1. Neon dashboard'a giriş yap
2. "New Project" butonuna tıkla
3. Proje adı gir: `shorturl`
4. Database adı: `shorturl`
5. Region seç (Avrupa için `eu-central-1` önerilir)
6. "Create project" butonuna tıkla

### 3. Connection String'i Al

1. Dashboard'da proje açılmış olacak
2. "Connection string" bölümünü bul
3. "Pooled connection" seçeneğini kopyala
4. Format: `postgresql://user:password@host/dbname?sslmode=require`

### 4. Local .env Dosyasında Kullan

```env
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
```

## 📦 Render Deployment

### 1. GitHub'a Push Et

Repository'ni GitHub'a yükle:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

**Önemli**: `.env` dosyasını `.gitignore` dosyasına ekle:

```bash
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Add .env to gitignore"
git push
```

### 2. Render Web Service Oluştur

1. https://render.com adresine git
2. GitHub hesabınla giriş yap
3. "New Web Service" butonuna tıkla
4. GitHub repository'ni seç
5. Ayarları yap:
   - **Name**: `shorturl`
   - **Environment**: `Python 3`
   - **Region**: Closest to you
   - **Branch**: `main`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free (veya Pro)

### 3. Environment Variables Ekle

Render dashboard'da "Environment" bölümüne git:

```
SECRET_KEY=your-very-secure-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your-secure-password-here
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
FLASK_ENV=production
```

**DATABASE_URL değerini Neon'dan al!**

### 4. Deploy Et

"Create Web Service" butonuna tıkla. Deploy işlemi başlayacak.

Tamamlandığında, uygulama şu adreste açılacak:
```
https://shorturl.onrender.com
```

## 🌐 Özel Domain Kullanımı

### 1. Domain Satın Al

GoDaddy, Namecheap, Cloudflare vb. hizmetlerden domain satın al.

### 2. Render'da Custom Domain Ekle

1. Render web service dashboard'ında
2. "Settings" bölümüne git
3. "Custom Domain" seçeneğine tıkla
4. Domain adını gir (örn: `kisaurl.com`)
5. "Add Custom Domain" butonuna tıkla

### 3. DNS Kayıtlarını Ayarla

Domain sağlayıcısında DNS ayarlarına git:

**CNAME Kaydı Ekle:**
```
Name: @ (veya boş bırak)
Type: CNAME
Value: shorturl.onrender.com
TTL: 3600
```

Veya:

**A Kaydı (alternatif):**
Render'in verdiği IP adresini kullan.

### 4. SSL Sertifikası Aktif Ol

Render otomatik olarak SSL sertifikası yükleyecek (birkaç dakika sürebilir).

Ardından uygulamanız `https://kisaurl.com` adresinde açılacak.

## ⚠️ Önemli Notlar

### Render Ücretsiz Servisi

- Uygulamayı 15 dakika kullanmadığınızda uyku moduna geçer
- İlk tıklamada birkaç saniye gecikme olabilir
- Production için **Pro plan** önerilir

### Veritabanı

- Neon ücretsiz plan sınırsız database yönetir
- Ancak sınır olabilir (Neon kontrol et)
- Production için uygun storage kapasitesi seç

### Güvenlik

- `.env` dosyasını **hiçbir zaman** GitHub'a yükleme
- SECRET_KEY'i güçlü ve rastgele yap
- Admin şifresini güçlü kılını
- HTTPS her zaman kullan
- Production'da DEBUG mode kapalı

## 📊 Kullanım Örnekleri

### 1. Yeni Link Oluştur

```
Başlık: YouTube Kanalım
Uzun URL: https://www.youtube.com/@myhandle
Özel Kısa Kod: youtube
```

Sonuç: `https://yourdomain.com/youtube`

### 2. Otomatik Kod Oluştur

```
Başlık: LinkedIn Profilim
Uzun URL: https://www.linkedin.com/in/myprofile
Özel Kısa Kod: (boş bırak)
```

Sistem otomatik kod üretecek: `https://yourdomain.com/a7b9c2`

### 3. İstatistikleri Görüntüle

Dashboard'da "En Çok Tıklanan 5 Link" veya link detaylarından "İstatistikleri Gör" butonuyla:

- Toplam tıklama
- Cihaz türü dağılımı (Mobile/Desktop/Tablet)
- Tarayıcı dağılımı
- Günlere göre tıklama grafiği
- Referrer kaynakları
- IP listesi
- Son 50 tıklama kaydı

## 🔐 Güvenlik Özellikleri

- ✅ SQL injection koruması (SQLAlchemy ORM)
- ✅ CSRF token koruması
- ✅ Şifre hash'leme
- ✅ Session yönetimi
- ✅ Parameterized queries
- ✅ Environment variables
- ✅ HTTPS enforcement (production)

## 🐛 Troubleshooting

### Database Connection Error

```
Error: could not connect to database
```

**Çözüm:**
1. `.env` dosyasındaki DATABASE_URL'i kontrol et
2. PostgreSQL servisi çalışıyor mu kontrol et
3. Connection string formatı doğru mu kontrol et

### Port Already in Use

```
Error: Address already in use
```

**Çözüm:**
```bash
# Portu değiştir
python app.py --port 5001

# Veya .env dosyasında
PORT=5001
```

### Admin Giriş Başarısız

```
Kullanıcı adı veya şifre yanlış
```

**Çözüm:**
1. `.env` dosyasındaki ADMIN_USERNAME ve ADMIN_PASSWORD'ü kontrol et
2. Python uygulamasını restart et
3. Browser cache'ini temizle

### Render'da Deployment Başarısız

**Logs bak:**
1. Render dashboard > Logs seçeneğine tıkla
2. Build hataları göreceksin

**Sık hatalar:**
- `requirements.txt` eksik paket
- `Procfile` yanlış format
- Environment variables eksik

## 📝 Proje Yapısı

```
shorturl/
├── app.py                 # Ana Flask uygulaması
├── requirements.txt       # Python bağımlılıkları
├── Procfile              # Render deployment yapısı
├── .env.example          # Environment template
├── .gitignore            # Git ignore kuralları
├── README.md             # Bu dosya
├── templates/            # HTML şablonları
│   ├── login.html       # Giriş sayfası
│   ├── dashboard.html   # Dashboard
│   ├── create_link.html # Yeni link formu
│   ├── edit_link.html   # Link düzenleme formu
│   ├── stats.html       # İstatistikler sayfası
│   └── error.html       # Hata sayfası
└── static/              # Statik dosyalar
    ├── style.css        # Stil dosyası
    └── script.js        # JavaScript dosyası
```

## 🤝 Katkıda Bulunma

1. Projeyi fork et
2. Feature branch oluştur (`git checkout -b feature/amazing-feature`)
3. Değişiklikleri commit et (`git commit -m 'Add amazing feature'`)
4. Branch'i push et (`git push origin feature/amazing-feature`)
5. Pull Request aç

## 📄 Lisans

Bu proje MIT Lisansı altında yayınlanmıştır. Detaylar için LICENSE dosyasını görüntüle.

## 👨‍💻 Destek

Sorun veya soru için:

1. **GitHub Issues**: https://github.com/yourusername/shorturl/issues
2. **Documentation**: Bu README'yi oku
3. **Logs**: `render logs` komutunu kullan

## 🎯 Gelecek Özellikler

- [ ] Link kategorileri
- [ ] Batch link oluşturma
- [ ] CSV export
- [ ] Advanced filtering
- [ ] Link şifresi
- [ ] Expiration date
- [ ] API tokens
- [ ] Webhook integrations
- [ ] Analytics dashboards
- [ ] Team collaboration

## 🌟 Beğendiysen

Projeyi GitHub'da ⭐ ile beğenebilirsin!

---

**Yapım Tarihi**: 2026  
**Son Güncelleme**: Ocak 2026  
**Versiyon**: 1.0.0

İyi kullanımlar! 🚀
