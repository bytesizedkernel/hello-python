print("Hello from OpenCode")
name = input("What is your name? ")
print("Hello, " + name)
for i in range(3):
    print("Hello again!")

def greet():
    print("Nice to meet you!")

greet()

with open("name.txt", "w") as f:
    f.write(name)

with open("name.txt","r") as f:
    saved_name = f.read()
    print("Saved name: " + saved_name)

names = ["Anna", "Kaiden", "Sean"]
for person in names:
    print ("Hello, " + person + "!")

