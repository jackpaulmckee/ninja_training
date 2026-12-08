print("Meow")
print("Meow")
print("Meow")

#####################


i = 3
while i != 0:
    print("Meow")
    i = i - 1

#######################

for i in [0, 1, 2]:
    print("Meow")

#######################

for i in range(3):
    print("Meow")

#####################

while True:
    n = int(input("what's n? "))
    if n < 0:
        continue
    else:
        break


####################


while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for i in range(n):
    print("Meaow")


######################


def main():
    number = get_number()
    meow(n)

def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n

def meow(n):
    for i in range(n):
        print("Meow")

main()



