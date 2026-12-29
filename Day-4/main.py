# Randomisation

# head or tails activity 
# first impot the random module
import random

test_seed=int(input("create seed number : "))
random.seed(test_seed)

random_value=random.randint(0,1)
if random_value==1:
    print("Head")
else:
    print("Tail")


# Who will pay the bill
test_seed=int(input("create seed number : "))
random.seed(test_seed)

nameAsvalue=input("eneter the name of the friends: ")
individuals=nameAsvalue.split(",")
length=len(individuals)
randomHolder=random.randint(0, length-1)
randomname=individuals[randomHolder]
print(f"for today {randomname} will pay the bill ☺️")
# print(random.choice(individuals))


