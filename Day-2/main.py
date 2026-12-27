# two_digit=input("enter 2 digit nember value: ")
# str_holder=str(two_digit)
# first_value=int(str_holder [0])
# second_value=int(str_holder [1])
# final_value=first_value + second_value
# print(final_value)

# BMI Calculator

weight=float(input("enter your weight in KG: "))
height=float(input("enter your heigth in M: "))
value=int(weight/ pow(height, 2))
print(f"Your BMI is : {value}")

# Age calculator
current_age=int(input("what is your age? "))
may_live=90
workingOn=may_live - current_age
x_week=48*workingOn
y_month=12*workingOn
z_year=workingOn
print(f"you may have : {x_week} weeks, {y_month} , months")