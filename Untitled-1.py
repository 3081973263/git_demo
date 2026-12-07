class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"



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

        another = input("Do you want to enter another dog? (yes/no): ")
        if another.lower() != 'yes':
            break
    #stm32c8t6
def ball:
    def __init__(self, color, size):
        self.color = color
        self.size = size

    def roll(self):
        return f"The {self.color} ball is rolling!"

def mac():
    while True:
        color = input("Enter the ball's color: ")
        size = input("Enter the ball's size: ")
        my_ball = ball(color, size)

        print(my_ball.roll())

        another = input("Do you want to enter another ball? (yes/no): ")
        if another.lower() != 'yes':
            break