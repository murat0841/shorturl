# TEST SENARYOLARI

Bu dosya URL Kısaltıcı uygulamasının test edilmesi için adım adım senaryoları içerir.

## ✅ Kurulum ve Başlama Testi

### 1. Local Ortamda Başarılı Kurulum

- [ ] Virtual environment oluşturuldu
- [ ] requirements.txt başarıyla kuruldu
- [ ] app.py çalışır halde
- [ ] Veritabanı bağlantısı başarılı
- [ ] http://localhost:5000 erişilebiliyor

### 2. Giriş Sayfası Erişim

- [ ] Login sayfası yükleniyor
- [ ] Sayfa responsive ve görünüyor
- [ ] Form inputları var
- [ ] "Giriş Yap" butonu görünüyor

## 🔐 Kimlik Doğrulama Testleri

### 3. Başarılı Admin Girişi

```
Adımlar:
1. Login sayfasına git
2. Kullanıcı Adı: admin
3. Şifre: your-secure-password
4. "Giriş Yap" butonuna tıkla

Beklenen Sonuç:
- Dashboard sayfasına yönlendir
- Başarı mesajı görünsün
- Navbar'da "Çıkış" butonu görünsün
```

### 4. Yanlış Kimlik Doğrulama

```
Adımlar:
1. Yanlış kullanıcı adı gir: "hacker"
2. Şifre gir: "wrongpass"
3. "Giriş Yap" butonuna tıkla

Beklenen Sonuç:
- Hata mesajı: "Kullanıcı adı veya şifre yanlış."
- Login sayfasında kal
- Hiçbir veri kaydedilmedi
```

### 5. Boş Alan Girişi

```
Adımlar:
1. Kullanıcı adını boş bırak
2. Şifre gir
3. "Giriş Yap" butonuna tıkla

Beklenen Sonuç:
- Form validation hatası
- Hata mesajı görsünür
- Login sayfasında kal
```

### 6. Logout (Çıkış)

```
Adımlar:
1. Admin olarak giriş yap
2. Navbar'da "Çıkış" butonuna tıkla

Beklenen Sonuç:
- Login sayfasına yönlendir
- Başarı mesajı: "Başarıyla çıkış yaptınız."
- Session temizlendi
```

## 🔗 Link Oluşturma Testleri

### 7. Başarılı Link Oluşturma (Özel Kod)

```
Form Verileri:
- Başlık: YouTube Kanalım
- Uzun URL: https://www.youtube.com/@myhandle
- Özel Kısa Kod: youtube

Adımlar:
1. Dashboard > "Yeni Link" butonuna tıkla
2. Formu doldur
3. "Link Oluştur" butonuna tıkla

Beklenen Sonuç:
- Başarı mesajı
- Kısa URL gösterilsin
- Linkler listesinde görünsün
```

### 8. Başarılı Link Oluşturma (Otomatik Kod)

```
Form Verileri:
- Başlık: LinkedIn Profilim
- Uzun URL: https://www.linkedin.com/in/myprofile
- Özel Kısa Kod: (boş bırak)

Adımlar:
1. Form gönder

Beklenen Sonuç:
- Otomatik 6 karakterlik kod oluşturuldu
- Kod unique (tekil)
- Başarı mesajı görsünür
```

### 9. Geçersiz URL Girişi

```
Test 1 - HTTP olmayan URL:
- URL: "www.example.com" (https:// yok)
- Beklenen: Hata mesajı "URL http:// veya https:// ile başlamalı"

Test 2 - Boş URL:
- URL: (boş)
- Beklenen: Hata mesajı "Uzun URL gereklidir."

Test 3 - Geçersiz URL:
- URL: "https://invalid url with spaces"
- Beklenen: Hata mesajı
```

### 10. Geçersiz Kısa Kod

```
Test 1 - Özel karakterler:
- Kod: "my@code!"
- Beklenen: Hata "sadece harf, rakam, tire ve alt çizgi içerebilir"

Test 2 - Türkçe karakterler:
- Kod: "türkçe"
- Beklenen: Hata

Test 3 - Çok uzun kod:
- Kod: "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
- Beklenen: Hata

Test 4 - Zaten kullanılan kod:
- Kod: "youtube" (önceden oluşturuldu)
- Beklenen: Hata "Bu kısa kod zaten kullanılıyor"
```

### 11. Boş Alan Hatası

```
Test 1 - Başlık boş:
- Başlık: (boş)
- URL: https://example.com
- Beklenen: Hata "Başlık gereklidir."

Test 2 - Her alan boş:
- Beklenen: Browser validation hatası
```

## ✏️ Link Düzenleme Testleri

### 12. Başarılı Link Düzenleme

```
Adımlar:
1. Linkler sayfasında varolan bir link bul
2. "✎" (edit) butonuna tıkla
3. Başlığı değiştir: "Eski Başlık" → "Yeni Başlık"
4. "Güncelle" butonuna tıkla

Beklenen Sonuç:
- Başarı mesajı
- Dashboard'a yönlendir
- Başlık güncellenmiş olsun
```

### 13. Link Durumu Değiştirme

```
Test 1 - Aktif → Pasif:
1. Aktif link seç
2. "⚙️" (toggle) butonuna tıkla
3. Status "Pasif" olsun

Test 2 - Pasif link'e erişim:
1. Pasif link kodunu ziyaret et
2. "Bu bağlantı artık aktif değil" mesajı görsünür
```

### 14. Kısa Kod Değiştirme Çakışması

```
Adımlar:
1. Link A: code = "link1"
2. Link B: code = "link2"
3. Link B'yi düzenle, kodu "link1" yap
4. Güncelle

Beklenen Sonuç:
- Hata mesajı "Bu kısa kod zaten kullanılıyor"
- Kod değişmedi
```

## 🗑️ Link Silme Testleri

### 15. Link Silme Onayı

```
Adımlar:
1. Linkler sayfasında bir link seç
2. "🗑️" (delete) butonuna tıkla
3. Confirm dialog çıksın

Beklenen Sonuç:
- "Bu linki silmek istediğinize emin misiniz?" mesajı
```

### 16. Link Silme İşlemi

```
Adımlar:
1. Linkler sayfasında link say: N
2. Bir link seç, sil
3. Linkler sayfasında link say: N-1

Beklenen Sonuç:
- Link silindi
- Bağlı tıklama kayıtları da silindi
- Başarı mesajı görsünür
```

## 🔀 Yönlendirme Testleri

### 17. Başarılı Yönlendirme (302 Redirect)

```
Adımlar:
1. Kısa URL'ye git: https://domain.com/youtube
2. Otomatik yönlendir
3. Hedef URL'ye git

Beklenen Sonuç:
- Browser location bar hedef URL'yi gösteriyor
- 302 redirect status
- Tıklama kaydı oluştu
```

### 18. Bulunamayan Link (404)

```
Adımlar:
1. Var olmayan koda git: https://domain.com/nonexistent

Beklenen Sonuç:
- Error page görsünür
- "404 - Sayfa Bulunamadı"
- "Bu bağlantı bulunamadı." mesajı
```

### 19. Pasif Link Erişimi

```
Adımlar:
1. Pasif link koduna git

Beklenen Sonuç:
- Error page görsünür
- "403 - Erişim Reddedildi"
- "Bu bağlantı artık aktif değil." mesajı
- Tıklama kaydı oluşmadı
```

## 📊 Dashboard Testleri

### 20. Dashboard KPI Kartları

```
Kontrol Et:
- Toplam Link: Doğru sayı
- Aktif Link: Aktif linkler
- Pasif Link: Pasif linkler
- Toplam Tıklama: Link.click_count toplamı

Adımlar:
1. 5 link oluştur
2. 2 tanesini pasifleştir
3. 3'üne 5 kez tıkla
4. Dashboard'ı yenile

Beklenen Sonuç:
- Toplam Link: 5
- Aktif Link: 3
- Pasif Link: 2
- Toplam Tıklama: 15
```

### 21. En Çok Tıklanan 5 Link

```
Adımlar:
1. 5 link oluştur
2. Farklı sayılarda tıkla (5, 10, 3, 8, 15)
3. Dashboard bak

Beklenen Sonuç:
- Sıra doğru (15, 10, 8, 5, 3)
- Max 5 link gösterilir
```

### 22. Son Oluşturulan Linkler

```
Adımlar:
1. 15 link oluştur
2. Dashboard'da "Son Oluşturulan 10 Link" bölümü

Beklenen Sonuç:
- Max 10 link gösterilir
- Oluşturulma tarihine göre sıralanmış (en yeni önce)
```

### 23. Son Tıklamalar

```
Adımlar:
1. Birkaç link oluştur
2. Farklı sırada tıkla
3. Dashboard'da "Son 10 Tıklama" bölümü

Beklenen Sonuç:
- En son 10 tıklama gösterilir
- Saat bilgisi doğru
```

## 📈 İstatistik Sayfası Testleri

### 24. Link İstatistikleri Sayfası

```
Adımlar:
1. Bir link'e 20 kez tıkla (farklı cihazlardan)
2. Link listesinde "📈" butonuna tıkla

Beklenen Sonuç:
- İstatistik sayfası açıldı
- Toplam Tıklama: 20
- Grafikler görsünür
```

### 25. Cihaz Türü Tespiti

```
Test Senaryoları:
1. Desktop tarayıcıdan tıkla → "Desktop" kaydedilir
2. Mobile tarayıcıdan tıkla → "Mobile" kaydedilir
3. Tablet User-Agent → "Tablet" kaydedilir

Beklenen Sonuç:
- Stats sayfasında dağılım doğru
- Doughnut chart görsünür
```

### 26. Tarayıcı Tespiti

```
Test Senaryoları:
1. Chrome'dan tıkla → "Chrome" kaydedilir
2. Firefox'tan tıkla → "Firefox" kaydedilir
3. Safari'den tıkla → "Safari" kaydedilir

Beklenen Sonuç:
- Stats sayfasında tarayıcılar listelenir
```

### 27. Günlere Göre Grafik

```
Adımlar:
1. Bir linke 30 gün içinde farklı günlerde tıkla
2. İstatistik sayfasına git

Beklenen Sonuç:
- Line chart görsünür
- Son 30 günün tıklamaları
- Tarihler X-axis'te
```

### 28. Referrer Kaynakları

```
Adımlar:
1. Farklı referrer kaynaklarından tıkla
2. İstatistik sayfasında "Tıklamalar Nereden Geliyor?" bölümü

Beklenen Sonuç:
- Top referrers listelenir
- "Direct" de gösterilir
- Bar chart görsünür
```

## 🎫 QR Kod Testleri

### 29. QR Kod İndirme

```
Adımlar:
1. Link listesinde bir link bul
2. "/qr/[code]" URL'sini ziyaret et

Beklenen Sonuç:
- PNG resim indirilir
- Dosya: qr_[code].png
- QR kod taranabilir ve hedef URL'ye gidiyor
```

## 🔐 Güvenlik Testleri

### 30. Session Koruması

```
Adımlar:
1. Giriş yapma
2. Browser private window'da aynı domain'e git
3. Dashboard'a erişmeyi dene

Beklenen Sonuç:
- Private window'da erişim yok
- Login sayfasına yönlendir
```

### 31. SQL Injection Testi

```
Adımlar:
1. Kod alanına gir: "'; DROP TABLE links; --"
2. Form gönder

Beklenen Sonuç:
- Hata mesajı (injection değil)
- Tablo silinmedi
- Uygulama çalışmaya devam ediyor
```

### 32. CSRF Koruması

```
Adımlar:
1. Form HTML'ini inspekt et
2. CSRF token var mı kontrol et

Beklenen Sonuç:
- Her formda token var
```

## 🚀 Production (Render) Testleri

### 33. Render Deployment

```
Adımlar:
1. GitHub'a push et
2. Render deployment başlat
3. Build log'u kontrol et

Beklenen Sonuç:
- Build başarılı
- Uygulama açılıyor
```

### 34. Environment Variables

```
Adımlar:
1. Render dashboard > Environment
2. DATABASE_URL, SECRET_KEY vs kontrol et

Beklenen Sonuç:
- Tüm variables set edilmiş
- Uygulama bağlantı yapabiliyor
```

### 35. Neon Database Bağlantısı

```
Adımlar:
1. Neon connection string kullan
2. Render'da DATABASE_URL ayarla
3. Uygulama çalışıyor mu kontrol et

Beklenen Sonuç:
- Bağlantı başarılı
- Database tablolar oluşturuldu
- Operasyonlar normal
```

## ✔️ Performans Testleri

### 36. Link Oluşturma Hızı

```
Adımlar:
1. 100 link oluştur
2. Her bir oluşturma zamanını ölç

Beklenen Sonuç:
- Her bir < 1 saniye
- Sistem stabil kalıyor
```

### 37. Büyük Sayılarda Yönlendirme

```
Adımlar:
1. 10.000 tıklama simüle et
2. Yönlendirme hızı test et

Beklenen Sonuç:
- Redirect < 500ms
- Database sorgular optimize
```

## 📱 Responsive Design Testleri

### 38. Mobile Tasarım

```
Test Cihazları:
- iPhone 12 (390x844)
- iPhone SE (375x667)
- Galaxy S21 (360x800)
- iPad (768x1024)

Kontrol Et:
- [ ] Navbar responsive
- [ ] Tablolar scroll yapabiliyor
- [ ] Butonlar dokunmaya hazır
- [ ] Text okunaklı
- [ ] Formlar kullanılabilir
```

### 39. Tablet Tasarım

```
Test:
- iPad Pro (1024x1366)
- Galaxy Tab (600x960)

Kontrol Et:
- [ ] Grid layout doğru
- [ ] Yazı okunabilir
- [ ] Butonlar erişilebilir
```

## 🌐 Cross-Browser Testleri

### 40. Tarayıcı Uyumluluğu

```
Tarayıcılar:
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

Kontrol Et Her Tarayıcıda:
- [ ] Login sayfası açılıyor
- [ ] Dashboard render ediyor
- [ ] Grafikler görsünür
- [ ] Formlar çalışıyor
- [ ] Redirect işleri yapıyor
```

---

## Test Özeti

**Toplam Test Senaryosu**: 40+

Bunların hepsini çalıştırdıktan sonra sistem production-ready.

### Hızlı Test Checklist

- [ ] Kurulum başarılı
- [ ] Login/Logout çalışıyor
- [ ] Link CRUD işlemleri çalışıyor
- [ ] Yönlendirme (302 redirect) çalışıyor
- [ ] İstatistikler kaydediliyor
- [ ] Dashboard verileri doğru
- [ ] Mobile responsive
- [ ] QR kod indiriliyor
- [ ] Render deployment başarılı
- [ ] Neon database bağlı

Hepsi ✅ ise, başarıyla tamamlandı! 🎉
