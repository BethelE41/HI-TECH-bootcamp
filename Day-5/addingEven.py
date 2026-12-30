# sum of all even numbers from 1 - 100
total=0
for num in range(1, 101):
    if(num%2==0):
        total+=num
print(f"sum of all even numbers 1-100 is {total}")