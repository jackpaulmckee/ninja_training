# --- Ask the user for their name
name = input("What's your name? ")

# --- Remove whitespace from string and capitalize
name = name.strip().title()

# --- Split the user's name into first name and last name
first, last = name.split(" ")

# --- Say hello to the user
print("hello,", name)

print("hello, ", end="???")
print(name)

print(f"hello, {name}")

print(f"hello, {last}")