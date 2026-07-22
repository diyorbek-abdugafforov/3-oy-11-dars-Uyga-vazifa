from datetime import datetime, date

sana_str = input("Tug'ilgan sanangizni kiriting (YYYY-MM-DD): ")
yil, oy, kun = map(int, sana_str.split("-"))
tugilgan_sana = date(yil, oy, kun)
bugun = date.today()
yashagan_kunlari = (bugun - tugilgan_sana).days
keyingi_tk = date(bugun.year, oy, kun)
if keyingi_tk < bugun:
    keyingi_tk = date(bugun.year + 1, oy, kun)
qolgan_kunlar = (keyingi_tk - bugun).days
print(f"Siz shu kungacha {yashagan_kunlari} kun yashadingiz.")

if qolgan_kunlar == 0:
    print("Bugun sizning tug'ilgan kuningiz! Tabriklaymiz! 🎉")
else:
    print(f"Keyingi tug'ilgan kuningizga {qolgan_kunlar} kun qoldi.")