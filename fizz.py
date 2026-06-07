print("Welcome to FizzBuzz!")
print("This program will print the numbers from 1 to a number you choose,\n but for multiples of 3 it will print 'Fizz' instead of the number,\n for multiples of 7 it will print 'Buzz',\n and for multiples of both 3 and 7 it will print 'FizzBuzz'.")
print("Please enter a number:")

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
