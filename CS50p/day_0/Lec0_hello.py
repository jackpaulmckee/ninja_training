# Ask the user for their name
name = input("What's your name? ").strip().title()

# Say hello to the user
print(f"hello, {name}")


############################################

name = input("what's your name?")
hello()
print(name)

######################################

def hello():
    print("hello")

name = input("what's your name?")
hello()
print(name)


######################################

def hello(to):
    print("hello", to)

name = input("what's your name?")
hello(name)



######################################

def hello(to="world"):
    print("hello", to)

hello()
name = input("what's your name?")
hello(name)


######################################

def main():
    name = input("What's your name? ")
    hello(name)    


def hello(to="world"):
    print("hello", to)


main()



######################################
# WHAT NOT TO DO:

def main():
    name = input("What's your name? ")
    hello()    


def hello():
    print("hello", name)


main()