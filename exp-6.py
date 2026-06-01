import random;
a=random.randrange(1,10);
print(a)
b=int(input("enter a value:"))
while a!=b:
    b=int(input("Guess a number between 1 and 10 :"))
print("Well Guessed!")
