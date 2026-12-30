# program that prints fizz if the number is divisible by 3, buzz if it is divisible by 5 and fizzbuzz if it is divisible by both numbers

for num in range(1,101):
    if num%3==0 and num%5==0:
        print(f"FizzBuzz-{num}")
    elif num%3==0:
        print(f"Fizz- {num}")
    elif num%5==0:
        print(f"Buzz- {num}")
  