def main():
    x = int(input("What's X?"))
    print("X squared is ", square(x))

def square(n):
    return pow(n, 3)

main()
