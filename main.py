sayi = int(input("4 basamaklı bir sayı giriniz: "))
kare = sayi ** 2
kareStr = str(kare)

print("Sayının karesi:", kareStr)
if len(kareStr) < 8:
    fark = 8 - len(kareStr)
    kare_str = '0' * fark + kareStr
    print("Başına sıfır eklendi:", kare_str)
else:
    print("Zaten 8 basamaklı:", kareStr)

ortaBasamaklar = kareStr[len(kareStr)//2 - 2 : len(kareStr)//2 + 2]
print("Ortadaki 4 basamak:", ortaBasamaklar)

ortasayi = int(ortaBasamaklar)
print("Orta sayı (int):", ortasayi)
