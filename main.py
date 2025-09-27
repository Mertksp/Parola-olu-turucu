import random

karakter_seti="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

parola_uzunlugu=int(input("Parola uzunluğu giriniz."))
parola=""
for i in range(parola_uzunlugu):
    secilen_karakter=random.choice(karakter_seti)
    parola=secilen_karakter+parola
print(parola)
