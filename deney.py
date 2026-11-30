import random

def main():
    randomNumber = rng(1,20)
    guesser(randomNumber)

def rng(a, b):
    n = random.randint(a, b)
    return n

def guesser(realanswer):
    while True:
        try:
            guess = int(input("Bir tam sayı tahmin et bakalım. \n"))
        except ValueError:
            print("tam sayı gir la")
            continue

        diff = abs(realanswer - guess)

        if diff == 0:
            print("tebrikler buldun")
            break
        elif diff <= 3:
            print("sıcak")
        elif diff <= 5:
            print("ılık")
        else:
            print("soğuk")

main()