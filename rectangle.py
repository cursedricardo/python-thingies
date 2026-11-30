def main():
    
    while True:
        try:
            x = int(input("Width? "))
            y = int(input("Height? "))

        except ValueError:
            print("Tam sayı gir la")

        else:
            break
            
    generator(x, y)

def generator(variable1, variable2):
    width = "#" * variable1
    height = int(variable2)
    for _ in range(height):
        print(width)

main()