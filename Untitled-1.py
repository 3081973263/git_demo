class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"

    def birthday(self):
        self.age += 1
        return f"Happy Birthday {self.name}! You are now {self.age} years old."

while True:
    name = input("Enter your dog's name: ")
    age = int(input("Enter your dog's age: "))
    my_dog = dog(name, age)

    print(my_dog.bark())
    print(my_dog.birthday())

    another = input("Do you want to enter another dog? (yes/no): ")
    if another.lower() != 'yes':
        break
def main():
    while True:
        name = input("Enter your dog's name: ")
        age = int(input("Enter your dog's age: "))
        my_dog = dog(name, age)

        print(my_dog.bark())
        print(my_dog.birthday())

        another = input("Do you want to enter another dog? (yes/no): ")
        if another.lower() != 'yes':
            break
    