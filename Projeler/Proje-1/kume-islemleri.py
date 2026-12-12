import json
import time

dosya_adi = input("Dosya adini gir: ")

f = open(dosya_adi)
veri = json.load(f)
f.close()

a = set(veri["liste1"])
b = set(veri["liste2"])

sure = time.time()
birlesim = a | b
Sure1 = time.time() - sure

sure = time.time()
kesisim = a & b
Sure2 = time.time() - sure

sure = time.time()
fark1 = a - b
Sure3 = time.time() - sure

sure = time.time()
fark2 = b - a
Sure4 = time.time() - sure

sonuc = {
    "birlesim": list(birlesim),
    "birlesim-sure": Sure1,
    "kesisim": list(kesisim),
    "kesisim-sure": Sure2,
    "a-fark-b": list(fark1),
    "a-fark-b-sure": Sure3,
    "b-fark-a": list(fark2),
    "b-fark-a-sure": Sure4
}

f = open("sonuclar.json", "w")
json.dump(sonuc, f)
f.close()

print("Bitti")