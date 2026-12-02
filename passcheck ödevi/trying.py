import sys
import random
import string

buyukharfler = string.ascii_uppercase
kucukharfler = string.ascii_lowercase
semboller = string.punctuation
sayilar = string.digits
toplam = buyukharfler + kucukharfler + semboller + sayilar
sayi = int(8)

for _ in range(sayi):
    random.choice(toplam)

