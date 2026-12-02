from random import choice
from random import shuffle
from random import randint


ekip = ['mba','pat', 'şap','kuz']
shuffle(ekip)
para = choice(['yazı','tura']) 
sayı = randint(1, 20)

print(para)
print(sayı)

for eki in ekip:
    print(eki)