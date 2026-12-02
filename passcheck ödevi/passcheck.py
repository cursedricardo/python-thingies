import sys
import random
import string

buyukharfler = string.ascii_uppercase
kucukharfler = string.ascii_lowercase
semboller = string.punctuation
sayilar = string.digits
toplam = buyukharfler + kucukharfler + semboller + sayilar

#def main():
  # if sys.argv[1] == 'uret' and int(sys.argv[2]) >= 8:
  # uret(sys.argv[2])


 #  if sys.argv[1] == 'kontrol' and len(sys.argv[2:]) != 0:
 #  kontrol()


def uret(x):
   sayi = int(x)- 4
   secilenler = [
      random.choice(buyukharfler),
      random.choice(kucukharfler),
      random.choice(semboller),
      random.choice(sayilar),
   ]
   kalanlar = random.choices(toplam, k = sayi)
   
   new = secilenler + kalanlar
   random.shuffle(new)
   return new





#def kontrol(x):

uret(9)