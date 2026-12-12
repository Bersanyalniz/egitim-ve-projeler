import time

dosya_adi = input("Dosya adini gir: ")

f = open(dosya_adi, "r", encoding="utf-8")
metin = f.read()
f.close()

sure = time.time()

cumle_yazi = metin.replace("!", ".").replace("?", ".")
parcalar = cumle_yazi.split(".")
cumle_sayisi = 0
for p in parcalar:
    if p.strip() != "":
        cumle_sayisi = cumle_sayisi + 1

temiz = metin.lower()
for nokta in ".,!?;:":
    temiz = temiz.replace(nokta, "")

kelimeler = temiz.split()
toplam_kelime = len(kelimeler)

sayac = {}
harf_toplam = 0
for k in kelimeler:
    harf_toplam = harf_toplam + len(k)
    if k in sayac:
        sayac[k] = sayac[k] + 1
    else:
        sayac[k] = 1

en_cok_kelime = ""
en_cok_sayi = 0
for k in sayac:
    if sayac[k] > en_cok_sayi:
        en_cok_sayi = sayac[k]
        en_cok_kelime = k

if toplam_kelime > 0:
    ortalama = round(harf_toplam / toplam_kelime, 2)
else:
    ortalama = 0

s1 = time.time() - sure

print("Toplam kelime:", toplam_kelime)
print("En cok gecen kelime:", en_cok_kelime, "-", en_cok_sayi)
print("Cumle sayisi:", cumle_sayisi)
print("Ortalama kelime uzunlugu:", ortalama)

aranan = input("Aranacak kelime: ")

sure = time.time()
bulunan = 0
for k in kelimeler:
    if k == aranan.lower():
        bulunan = bulunan + 1
s2 = time.time() - sure

print("Bulunan adet:", bulunan)

cevap = input("Kelime degistirilsin mi? (e/h): ")
yeni = "-"
degisen = 0
s3 = 0

if cevap == "e":
    yeni = input("Yeni kelime: ")
    sure = time.time()
    degisen = metin.count(aranan)
    yeni_metin = metin.replace(aranan, yeni)
    s3 = time.time() - sure

    f = open("degistirilmis_metin.txt", "w", encoding="utf-8")
    f.write(yeni_metin)
    f.close()
    print("Degistirilmis metin kaydedildi.")

f = open("operation_report.txt", "w", encoding="utf-8")
f.write("Dosya: " + dosya_adi + "\n")
f.write("Toplam kelime: " + str(toplam_kelime) + "\n")
f.write("En çok geçen kelime: " + en_cok_kelime + " (" + str(en_cok_sayi) + ")\n")
f.write("Cümle Sayısı: " + str(cumle_sayisi) + "\n")
f.write("Ortalama kelime uzunluğu: " + str(ortalama) + "\n")
f.write("Analiz süresi: " + str(s1) + "\n")
f.write("Aranan kelime: " + aranan + "\n")
f.write("Yeni kelime: " + yeni + "\n")
f.write("Bulunan sayi: " + str(bulunan) + "\n")
f.write("Arama süresi: " + str(s2) + "\n")
f.write("Değiştirilen sayi: " + str(degisen) + "\n")
f.write("Değiştirme süresi: " + str(s3) + "\n")
f.close()

print("Bitti")