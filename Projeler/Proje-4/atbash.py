import time

kucuk = "abcçdefgğhıijklmnoöprsştuüvyz"
buyuk = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
kucuk_ters = kucuk[::-1]
buyuk_ters = buyuk[::-1]

def atbash(metin):
    sonuc = ""
    for harf in metin:
        if harf in kucuk:
            sira = kucuk.index(harf)
            sonuc = sonuc + kucuk_ters[sira]
        elif harf in buyuk:
            sira = buyuk.index(harf)
            sonuc = sonuc + buyuk_ters[sira]
        else:
            sonuc = sonuc + harf
    return sonuc

dosya_adi = input("Dosya adini gir: ")

f = open(dosya_adi, "r", encoding="utf-8")
metin = f.read()
f.close()

sure = time.time()
sifreli = atbash(metin)
s1 = time.time() - sure

f = open("sifreli.txt", "w", encoding="utf-8")
f.write(sifreli)
f.close()

f = open("sifreli.txt", "r", encoding="utf-8")
okunan_sifreli = f.read()
f.close()

sure = time.time()
cozulen = atbash(okunan_sifreli)
s2 = time.time() - sure

f = open("cozulen.txt", "w", encoding="utf-8")
f.write(cozulen)
f.close()

f = open("sureler.txt", "w", encoding="utf-8")
f.write("Sifreleme suresi: " + str(s1) + "\n")
f.write("Cozme suresi: " + str(s2) + "\n")
f.close()

print("Sifreleme suresi:", s1)
print("Cozme suresi:", s2)
print("Bitti")