
---

# Soundpad Full Deluxe

Python ile geliştirilmiş, ses dosyalarını kısayol tuşlarıyla çalmanı sağlayan basit bir Soundpad uygulaması.
Sesler **VB-Audio Virtual Cable** üzerinden hem OBS/Discord'a hem de kendi kulaklığına aktarılır.
Aynı anda sadece bir ses çalabilir. Yeni ses başlamadan önce mevcut ses bitmelidir.

---

## Özellikler

* Ses dosyalarını klasörden otomatik yükleme
* Her dosya için kısayol tuşu atama
* Tek tuşla ses çalma
* Aynı anda yalnızca bir ses oynatma (üst üste bindirme yok)
* Arayüzden yeni ses ekleme
* Manuel ses oynatma
* Çalan sesi durdurma
* OBS ve Discord uyumlu (VB-Cable ile)

---

## Kurulum

1. Bu projeyi indir veya kopyala:

   ```bash
   git clone https://github.com/ALILIGE/soundpad.git
   cd soundpad
   ```
2. Gerekli bağımlılıkları kur:

   ```bash
   pip install -r requirements.txt
   ```
3. VB-Audio Virtual Cable indir ve kur:
   [https://vb-audio.com/Cable/](https://vb-audio.com/Cable/)

---

## OBS Ses Yönlendirme Ayarları (VB-Cable ile)

Soundpad Full Deluxe, sesleri **VB-Audio Virtual Cable** üzerinden yönlendirir.
Böylece hem kendi kulaklığında duyarsın hem de OBS yayınına aktarabilirsin.

### 1. VB-Cable Kurulumu

1. [VB-Audio Cable](https://vb-audio.com/Cable/) indir ve kur.
2. Kurulumdan sonra bilgisayarını yeniden başlat.
3. Ses aygıtları listesinde yeni cihazları göreceksin:

   * **CABLE Input (VB-Audio Virtual Cable)** → Ses giriş aygıtı
   * **CABLE Output (VB-Audio Virtual Cable)** → Ses çıkış aygıtı

> Programımız, sesleri **CABLE Input** üzerine gönderir.
> OBS veya Discord gibi uygulamalar ise **CABLE Output** üzerinden bu sesleri alır.

---

### 2. OBS’te Ayarlar

1. OBS’i aç.
2. **Ayarlar (Settings)** → **Ses (Audio)** menüsüne git.
3. **Mikrofon/Auxiliary Audio Device 1** kısmına:

   ```
   CABLE Output (VB-Audio Virtual Cable)
   ```

   seç.
4. Değişiklikleri kaydet.

Artık Soundpad’de çaldığın sesler, OBS yayınında mikrofon gibi algılanacaktır.

---

### 3. Kendi Sesini ve Efektleri Aynı Anda Yayına Vermek

* Eğer hem **kendi mikrofonunu** hem de Soundpad seslerini duyurmak istiyorsan:

  1. OBS’te ikinci bir ses kaynağı ekle:

     * **Kaynak Ekle → Ses Girişi Yakalama**
     * Kendi mikrofonunu seç.
  2. Böylece hem mikrofon hem de Soundpad sesleri yayına gider.

---

### 4. Test Etme

* OBS’te **Mikser** bölümünü aç.
* Tuş atadığın bir sesi çal.
* **CABLE Output** kanalının yeşil ses göstergesinin hareket ettiğini görmelisin.
* Test yayını başlatarak doğrulayabilirsin.

---

## Discord Ses Yönlendirme (VB-Cable ile)

Soundpad seslerini Discord üzerinden arkadaşlarına dinletmek için şu adımları uygula:

### 1. Discord Ayarları

1. Discord’u aç ve **Ayarlar → Ses ve Video** menüsüne gir.
2. **Giriş Aygıtı (Input Device)** olarak:

   ```
   CABLE Output (VB-Audio Virtual Cable)
   ```

   seç.
3. **Çıkış Aygıtı (Output Device)** olarak kulaklığını/hoparlörünü seç.

> Artık Soundpad’den çalan sesler arkadaşlarına direkt iletilecektir.

---

### 2. Mikrofon ve Soundpad Seslerini Aynı Anda Göndermek

* Eğer hem kendi mikrofonunu hem de Soundpad seslerini aynı anda iletmek istiyorsan:

  1. **VB-Audio VoiceMeeter** veya benzeri bir ses miks yazılımı kullan.
  2. Mikrofon ve Soundpad seslerini tek bir sanal kabloya yönlendir.
  3. Discord’da giriş aygıtı olarak bu sanal kabloyu seç.

---

### 3. Test Etme

* Discord’da **Sesli Kanal** aç.
* Tuş atadığın bir sesi çal.
* Arkadaşlarının sesleri duyup duymadığını kontrol et.

---

Bu README ile hem **OBS** hem de **Discord** için ses yönlendirme rehberi tamamdır.

---
