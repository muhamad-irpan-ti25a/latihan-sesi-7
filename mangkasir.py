total_belanja = int(input("masukkan total belanja :"))
ongkir = int(input("masukkan ongkir :"))
member = input("masukkan meber premium (Ya / Tidak :)")
hari = input("masukkan hari :")

#promo ongkir 
if total_belanja >= 400000:
    ongkir_disc = 1.0
elif total_belanja >= 250000:
    ongkir_disc = 0.75
elif total_belanja >= 150000:
    ongkir_disc = 0.50
else:
    ongkir_disc = 0

promo_ongkir = ongkir - (ongkir * ongkir_disc)

#cashback

if total_belanja >= 300000:
    cashback = 0.10
elif total_belanja >= 200000:
    cashback = 0.07
elif total_belanja >= 100000 :
    cashback = 0.05
else:
    cashback = 0

#tambahan cashback

if member.lower() == "ya":
    cashback += 0.05

if hari.lower() == "sabtu":
    cashback += 0.03

#batas cashback

if cashback >= 0.15:
    cashback = 0.15


total_cahsback = total_belanja * cashback

total_belanja_dan_ongkir = total_belanja + promo_ongkir - total_cahsback

print("Total cashback", total_cahsback)
print("ongkir setelah didiskon", promo_ongkir)
print("Total belanja ditambah ongkir dan dikurangi cashback :", total_belanja_dan_ongkir)