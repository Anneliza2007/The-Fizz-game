print(" Hello, World! ")
print("Welcome to FizzBuzz!")
print("Please enter a number: ")
def FizzBuzz(z):
    for n in range (1,z+1):
        if n%7==0 and n%3==0:
            print("FizzBuzz")
        elif n%7==0:
            print("Buzz")
        elif n%3==0:
            print("Fizz")
        else:
            print(str(n))

a= int(input())
FizzBuzz(a)
