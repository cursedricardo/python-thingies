import os

def main():
    number = get_number()
    icedtea(number)

def get_number():
    n = int(input("Kaç Iced Tea? "))
    return n

def icedtea(n):
    if n > 0:
        os.system("afplay icedtea.mp3 &")

        for _ in range(n):
            print("Iced Tea")
            
    else:
        print("Bilgi isteyeceksen içeceğinide alıcaksın.")

main()