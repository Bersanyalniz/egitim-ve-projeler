import sys
import zmq
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QListWidget, QLabel

context = zmq.Context()
soket = context.socket(zmq.REQ)
soket.connect("tcp://localhost:5555")

app = QApplication(sys.argv)
pencere = QWidget()
pencere.setWindowTitle("Kutuphane Sistemi")
pencere.resize(450, 450)

duzen = QVBoxLayout()

arama_girdi = QLineEdit()
arama_girdi.setPlaceholderText("Kitap veya yazar ara")
ara_btn = QPushButton("Ara")
listele_btn = QPushButton("Tumunu Listele")

liste = QListWidget()

odunc_btn = QPushButton("Secili Kitabi Odunc Al")
iade_btn = QPushButton("Secili Kitabi Iade Et")

ad_girdi = QLineEdit()
ad_girdi.setPlaceholderText("Yeni kitap adi")
yazar_girdi = QLineEdit()
yazar_girdi.setPlaceholderText("Yazar adi")
ekle_btn = QPushButton("Kitap Ekle")

sonuc_yazi = QLabel("Hazir")

def listeyi_guncelle(kitaplar):
    liste.clear()
    for k in kitaplar:
        yazi = str(k["id"]) + " - " + k["ad"] + " - " + k["yazar"] + " - " + k["durum"]
        liste.addItem(yazi)

def listele():
    soket.send_json({"islem": "listele"})
    yanit = soket.recv_json()
    listeyi_guncelle(yanit["kitaplar"])
    sonuc_yazi.setText(yanit["mesaj"])

def ara():
    kelime = arama_girdi.text()
    soket.send_json({"islem": "ara", "kelime": kelime})
    yanit = soket.recv_json()
    listeyi_guncelle(yanit["kitaplar"])
    sonuc_yazi.setText(yanit["mesaj"])

def ekle():
    ad = ad_girdi.text().strip()
    yazar = yazar_girdi.text().strip()
    soket.send_json({"islem": "ekle", "ad": ad, "yazar": yazar})
    yanit = soket.recv_json()
    listeyi_guncelle(yanit["kitaplar"])
    sonuc_yazi.setText(yanit["mesaj"])
    if yanit["mesaj"] == "Kitap eklendi":
        ad_girdi.clear()
        yazar_girdi.clear()

def odunc_al():
    secili = liste.currentItem()
    if secili == None:
        sonuc_yazi.setText("Once listeden bir kitap secin")
        return
    kitap_id = int(secili.text().split(" - ")[0])
    soket.send_json({"islem": "odunc_al", "id": kitap_id})
    yanit = soket.recv_json()
    listeyi_guncelle(yanit["kitaplar"])
    sonuc_yazi.setText(yanit["mesaj"])

def iade_et():
    secili = liste.currentItem()
    if secili == None:
        sonuc_yazi.setText("Once listeden bir kitap secin")
        return
    kitap_id = int(secili.text().split(" - ")[0])
    soket.send_json({"islem": "iade_et", "id": kitap_id})
    yanit = soket.recv_json()
    listeyi_guncelle(yanit["kitaplar"])
    sonuc_yazi.setText(yanit["mesaj"])

ara_btn.clicked.connect(ara)
listele_btn.clicked.connect(listele)
ekle_btn.clicked.connect(ekle)
odunc_btn.clicked.connect(odunc_al)
iade_btn.clicked.connect(iade_et)

duzen.addWidget(arama_girdi)
duzen.addWidget(ara_btn)
duzen.addWidget(listele_btn)
duzen.addWidget(liste)
duzen.addWidget(odunc_btn)
duzen.addWidget(iade_btn)
duzen.addWidget(ad_girdi)
duzen.addWidget(yazar_girdi)
duzen.addWidget(ekle_btn)
duzen.addWidget(sonuc_yazi)

pencere.setLayout(duzen)
listele()
pencere.show()
sys.exit(app.exec_())