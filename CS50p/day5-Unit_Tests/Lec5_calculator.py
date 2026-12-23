def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    return n * n

if __name__ == "__main__":
    main()


# the above is what the square function is supposed to be, but he introduces a bug as shown below:

def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    return n + n

if __name__ == "__main__":
    main()


#### now the bug is that there's no int() in main


def main():
    x = input("What's x? ")
    print("x squared is", square(x))

def square(n):
    return n * n

if __name__ == "__main__":
    main()