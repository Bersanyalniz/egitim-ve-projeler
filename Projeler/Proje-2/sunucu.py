import json
import zmq

context = zmq.Context()
soket = context.socket(zmq.REP)
soket.bind("tcp://*:5555")

print("Sunucu calisiyor...")

def dosyayi_oku():
    f = open("ornek.json", "r", encoding="utf-8")
    veri = json.load(f)
    f.close()
    return veri

def dosyaya_yaz(veri):
    f = open("ornek.json", "w", encoding="utf-8")
    json.dump(veri, f, ensure_ascii=False, indent=4)
    f.close()

while True:
    istek = soket.recv_json()
    islem = istek["islem"]
    kitaplar = dosyayi_oku()
    yanit = {"mesaj": "Gecersiz islem", "kitaplar": kitaplar}

    if islem == "listele":
        yanit = {"mesaj": "Kitaplar listelendi", "kitaplar": kitaplar}

    elif islem == "ara":
        kelime = istek["kelime"].lower()
        bulunanlar = []
        for kitap in kitaplar:
            if kelime in kitap["ad"].lower() or kelime in kitap["yazar"].lower():
                bulunanlar.append(kitap)
        yanit = {"mesaj": str(len(bulunanlar)) + " kitap bulundu", "kitaplar": bulunanlar}

    elif islem == "ekle":
        ad = istek["ad"]
        yazar = istek["yazar"]
        if ad == "" or yazar == "":
            yanit = {"mesaj": "Kitap adi ve yazar bos olamaz", "kitaplar": kitaplar}
        else:
            if len(kitaplar) == 0:
                yeni_id = 1
            else:
                yeni_id = kitaplar[-1]["id"] + 1
            yeni_kitap = {
                "id": yeni_id,
                "ad": ad,
                "yazar": yazar,
                "durum": "Mevcut"
            }
            kitaplar.append(yeni_kitap)
            dosyaya_yaz(kitaplar)
            yanit = {"mesaj": "Kitap eklendi", "kitaplar": kitaplar}

    elif islem == "odunc_al":
        kitap_id = istek["id"]
        mesaj = "Kitap bulunamadi"
        for kitap in kitaplar:
            if kitap["id"] == kitap_id:
                if kitap["durum"] == "Mevcut":
                    kitap["durum"] = "Ödünç Alındı"
                    dosyaya_yaz(kitaplar)
                    mesaj = "Kitap odunc alindi"
                else:
                    mesaj = "Bu kitap zaten odunc alinmis"
        yanit = {"mesaj": mesaj, "kitaplar": kitaplar}

    elif islem == "iade_et":
        kitap_id = istek["id"]
        mesaj = "Kitap bulunamadi"
        for kitap in kitaplar:
            if kitap["id"] == kitap_id:
                if kitap["durum"] == "Ödünç Alındı":
                    kitap["durum"] = "Mevcut"
                    dosyaya_yaz(kitaplar)
                    mesaj = "Kitap iade edildi"
                else:
                    mesaj = "Bu kitap zaten mevcut"
        yanit = {"mesaj": mesaj, "kitaplar": kitaplar}

    soket.send_json(yanit)