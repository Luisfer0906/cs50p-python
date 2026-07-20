def main():
    x = int(input("what's is x? "))
    print("is squared is", square(x))


def square(n):
    return pow(n, 2)

main()
