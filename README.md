# BLM101 - Bilgisayar Mühendisliğine Giriş Dönem Projesi

## Öğrenci Bilgileri
- **Ad Soyad:** Elif Aydın
- **Öğrenci Numarası:** 26360859304
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi — Bilgisayar Mühendisliği

## Proje Konusu
**5. Grup: Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)**

Bu projede, karakterlerin bilgisayar ortamında sayısal olarak nasıl temsil edildiğini gösteren bir ASCII dönüştürücü ve Sezar şifreleme yöntemiyle metin şifreleme ve çözme işlemlerini gerçekleştiren bir Python konsol uygulaması geliştirilmiştir.

ASCII dönüştürücü, karakterlerin onluk ve ikilik karşılıklarını gösterirken Sezar şifreleme bölümü modüler aritmetik kullanarak metindeki İngilizce alfabe harflerini şifreler.

## Kurulum ve Çalıştırma

**Gereksinimler:**
- Python 3.x
- Ek bir kütüphane kurulumu gerekmemektedir.

**Çalıştırma Adımları:**

1. Projeyi bilgisayarınıza indirin veya klonlayın:

   ```bash
   git clone https://github.com/elifaydiinn/BLM101_26360859304_ElifAydin.git
   ```

2. Terminal veya komut istemcisini açarak projenin `src/` dizinine gidin:

   ```bash
   cd BLM101_26360859304_ElifAydin/src
   ```

3. Uygulamayı çalıştırın:

   ```bash
   python main.py
   ```

## Proje ve Algoritma Açıklaması

### Kod Mimarisi ve Fonksiyonlar

Uygulama, işlemleri birbirinden ayırmak ve kodun daha düzenli olmasını sağlamak amacıyla dört temel fonksiyondan oluşmaktadır.

**1. `ascii_tablosu_goster(metin)`**

- Kullanıcıdan alınan metindeki her karakteri döngü ile inceler.
- Python'ın yerleşik `ord()` fonksiyonu ile karakterin Unicode kod noktasını elde eder.
- `format(onluk, '08b')` kullanarak sayıyı en az 8 bitlik ikilik (binary) formata dönüştürür.
- Karakterlerin onluk ve ikilik karşılıklarını tablo düzeninde ekrana yazdırır.

Not: Standart ASCII karakterleri 0-127 aralığındadır. ASCII dışındaki karakterler için de Python'ın Unicode kod noktaları kullanılır.

**2. `sezar_sifrele(metin, anahtar)`**

- Metindeki yalnızca İngilizce alfabesine ait büyük (`A-Z`) ve küçük (`a-z`) harfleri, kullanıcının belirlediği anahtar kadar ileri kaydırır.
- Alfabenin sonuna gelindiğinde başa dönülmesini sağlamak için modüler aritmetik (`% 26`) kullanır.

Kullanılan matematiksel ifade:

\[
Yeni\ Kod = (ord(karakter)-Başlangıç+Anahtar)\mod 26+Başlangıç
\]

- Elde edilen sayısal değer `chr()` fonksiyonu ile tekrar karaktere dönüştürülür.
- Boşluklar, rakamlar, noktalama işaretleri ve İngilizce alfabesi dışındaki karakterler değiştirilmeden korunur.

**3. `sezar_coz(sifreli_metin, anahtar)`**

- Şifrelenmiş metni orijinal haline döndürür.
- Bunun için `sezar_sifrele()` fonksiyonunu negatif anahtar (`-anahtar`) ile çağırır.
- Böylece şifreleme işlemindeki harf kaydırma işlemi tersine çevrilmiş olur.

**4. `ana_menu()`**

- `while True` döngüsü içerisinde kullanıcıya etkileşimli bir konsol menüsü sunar.
- Kullanıcının seçimine göre ilgili fonksiyonu çalıştırır.
- Hatalı anahtar girişlerini `try-except` blokları ile kontrol eder.
- Kullanıcı 0 seçeneğini girdiğinde programdan çıkılır.

### Örnek Kullanım

Sezar şifreleme işlemine örnek:

- Giriş metni: `Hello World`
- Kaydırma anahtarı: `3`
- Şifrelenmiş metin: `Khoor Zruog`

Şifre çözme işleminde aynı anahtar kullanılarak orijinal metne tekrar ulaşılır.

## Kaynakça

- J. Glenn Brookshear & Dennis Brylow, *Bilgisayar Bilimine Giriş (Computer Science: An Overview)*, 13. Baskı, Pearson.
  - Bölüm 1: Veri Depolama
  - 1.1 Bitler ve Depolanmaları
  - 1.4 Bilginin Bit Desenleri Cinsinden Gösterimi
  - 1.8 Veri ve Programlama
