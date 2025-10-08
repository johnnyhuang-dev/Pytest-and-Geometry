def main():
    print("This program draws X's using the symbol #.")
    height = int(input("What height would you want the X to have? "))
    i = 1
    j = 1
    while i <= height:
        while j <= height:
            if j == i or j == height - (i - 1):
                print("#", end="")
                j = j + 1
            else:
                print(" ", end="")
                j = j + 1
        print()
        i = i + 1
        j = 1
        

if __name__ == "__main__":
    main()