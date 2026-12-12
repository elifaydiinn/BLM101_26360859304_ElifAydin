# BLM101 - Bilgisayar Mühendisliğine Giriş Dönem Projesi
# Proje 5: Karakter Temsili ve Metin Gizleme (ASCII & Sezar Şifreleme) 

def ascii_tablosu_goster(metin):
    """
    Kullanıcıdan alınan metindeki her bir karakterin
    onluk (decimal) ve 8-bit ikilik (binary) ASCII karşılığını yazdırır.
    """
    print("\n" + "=" * 52)
    print(f"{'Karakter':<12} | {'Onluk (Decimal)':<16} | {'İkilik (8-Bit Binary)'}")
    print("-" * 52)
    
    # Metindeki her karakter tek tek döngüye alınır
    for karakter in metin:
        onluk = ord(karakter)               # Karakterin ASCII tablosundaki sayısal karşılığı
        ikilik = format(onluk, '08b')       # Sayının 8 haneli ikilik (binary) gösterimi
        print(f"  '{karakter}'{'':<8} |       {onluk:<10} |       {ikilik}")
    print("=" * 52)


def sezar_sifrele(metin, anahtar):
    """
    Kullanıcıdan bir metin ve sayısal bir anahtar alır.
    Harfleri ASCII kodlarını kaydırarak şifreler
    Boşlukları ve noktalama işaretlerini bozmadan korur, yalnızca harfleri
    kaydırır.
    """
    sifreli_sonuc = ""
    
    for karakter in metin:
        # Büyük harf kontrolü (ASCII 65 - 90 arası)
        if 'A' <= karakter <= 'Z':
            baslangic = ord('A')
            # Harfi 0-25 aralığına indirip kaydırıyoruz, 26'ya göre mod alıp tekrar ASCII'ye çeviriyoruz
            yeni_kod = (ord(karakter) - baslangic + anahtar) % 26 + baslangic
            sifreli_sonuc += chr(yeni_kod)
            
        # Küçük harf kontrolü (ASCII 97 - 122 arası)
        elif 'a' <= karakter <= 'z':
            baslangic = ord('a')
            yeni_kod = (ord(karakter) - baslangic + anahtar) % 26 + baslangic
            sifreli_sonuc += chr(yeni_kod)
            
        # Harf dışındaki tüm karakterleri bozmadan ekliyoruz
        else:
            sifreli_sonuc += karakter
            
    return sifreli_sonuc


def sezar_coz(sifreli_metin, anahtar):
    """
    Şifrelenmiş metni, verilen anahtar kadar geriye kaydırarak orijinal haline döndürür.
    Matematiksel olarak (-anahtar) ile şifreleme yapmakla aynıdır.
    """
    return sezar_sifrele(sifreli_metin, -anahtar)


def ana_menu():
    """
    Kullanıcıya seçenekleri sunan ve seçime göre ilgili fonksiyonu çağıran ana döngü.
    """
    while True:
        print("\n--- ASCII & SEZAR ŞİFRELEME ---\n")
        print("1- Metnin ASCII Değerlerini Göster") # Karakterlerin onluk ve ikilik ASCII değerlerini tablolar
        print("2- Metni Şifrele (Sezar)")           # Kullanıcıdan metin ve anahtar alır harfleri kaydırıp şifreler
        print("3- Şifreli Metni Çöz")               # Şifreli metni ve anahtarı alır orijinal metne geri dönüştürür       
        print("0- Çıkış")                           # Kullanıcı çıkış seçeneğini seçtiğinde döngüyü sonlandırır.
        
        secim = input("Seçiminiz (0-3): ").strip()
        
        if secim == "1":
            metin = input("ASCII karşılığı gösterilecek metni girin: ")
            ascii_tablosu_goster(metin)
            
        elif secim == "2":
            metin = input("Şifrelenecek metni girin: ")
            try:
                anahtar = int(input("Kaydırma anahtarını girin: "))
                sonuc = sezar_sifrele(metin, anahtar)
                print(f"\nŞifrelenmiş Metin: {sonuc}")
            except ValueError:
                print("Hata! Lütfen anahtar olarak geçerli bir tam sayı girin!")
                
        elif secim == "3":
            sifreli_metin = input("Çözülecek şifreli metni girin: ")
            try:
                anahtar = int(input("Şifrelemede kullanılan anahtarı girin: "))
                sonuc = sezar_coz(sifreli_metin, anahtar)
                print(f"\nÇözülmüş (Orijinal) Metin: {sonuc}")
            except ValueError:
                print("Hata! Lütfen anahtar olarak geçerli bir tam sayı girin!")
                
        elif secim == "0":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen 0, 1, 2 veya 3 rakamlarından birini girin.")


# Program doğrudan çalıştırıldığında ana menüyü başlatır
if __name__ == "__main__":
    ana_menu()
