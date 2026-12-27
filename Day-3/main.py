# num=int(input("enter number to be checked"))
# if num%2==0:
#     print("it's even number!")
# else:
#     print("it's odd number")


# # BMI calculator v 2.0
# weight=float(input("enetr your weight: "))
# height=float(input("enetr your height: "))

# bmi_value=round(weight/height **2)

# if bmi_value <18.5:
#     print(f"your BMI is {bmi_value}, you are underweight")
# elif bmi_value<25:
#     print(f"your BMI is {bmi_value}, you are normal")
# elif bmi_value<30:
#       print(f"your BMI is {bmi_value}, you are overweight")
# elif bmi_value<35:
#      print(f"your BMI is {bmi_value}, you are obese")
# else :
#     print(f"your BMI is {bmi_value}, you are clinically obese")

# Leap year

# year=int(input("enter year to be checked: "))
# if year%4!=0:
#     print("Not leap year!")
# else:
#     if year%100==0:
#        print("leap year!")
#     else:
#         if year%400==0:
#          print("It's leap year!")
#         else:
#          print("Not leap year!")

# # pizza bill calculator
# bill=0
# size=input("which size do you want? S, M, L : ")
# if size=="S":
#    bill+=15
# elif size=="M":
#    bill+=20
# elif size=="L":
#     bill+=25
# pepperoni=input("Do yo want to add pepperoni? Y, N : ")
# if pepperoni=="Y":
#    if size=="S":
#     bill+=2
#    else:
#      bill+=3
# cheese=input("Do you want to add cheese? Y,N : ")
# if cheese=="Y":
#    bill+=1
# print(f"your totall bill is {bill}")

# # Love calculator
# name=input("enterr your full name: ").lower()
# name1=input("enter her/his name: ").lower()
# all_name=name+name1
# trueHolder=all_name.count("t")+all_name.count("r")+all_name.count("u")+all_name.count("e")
# loverHolder=all_name.count("l")+all_name.count("o")+all_name.count("v")+all_name.count("e")
# result=int(f"{trueHolder}{loverHolder}")
# if result<10 or result>90:
#    print(f"your score is {result}, you go together like coke and mentose")
# elif result>40 or result<50:
#    print(f"your score is {result}, you are alright together")
# else:
#    print(f"your score is {result}")

# Treasure Island

print('''
      ...
                                                       .ee$$$$$$$$$c
                                                     .d$$$$$$$$$$$$$$c
                                                 ...,,,,,3$$$$$$$$$$$$e
                                 .,,ccce$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$c
                      .,,,ccce$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
               .,ce$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$b
             .$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
             F?$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
             t`?$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
               `?$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
                 "?$$$$F?$$c`"%`$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$P
                  ".`"?$$c."""" .`"???$$PPFFF""3$$$$$$$$$$$$$$$$$$$$$$$$
                         "".d$$P"""  =4eec =$$$$$$$$$$$$$$$$$$P??",c$$$%
                         `?$$,,ze$$$$$ee$$$c "??????????"".,,c=",$$$$$F
                           "$$P""^""`"??$$$$$ec   =4eed$$P"".e$$$$$$$F
                            `?$$$."""?$ $$$$$$$$c """` ,ed" $$$$$$$$"
                              "$$$b,  ,d$$$$$$$$$$$$$$$$$".$$$$$$$$"
                               $$$$$$$$$$$$$$$$$$$$$$$$eeec`?$$$$F
                              .$$$$$$$$$$$$$$$$$$$$$$$$$$$$b."$$F
                            .d$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$e "
                           =$$$$???3$$$$$$$$$$$$$$$$$$$$$$$$$$$c  <.
                             `""$$$$$$$??$$$$$$$$$$$$$"$$$$$$$$$$b. ?n,
            __,,cccddF"^"?      ?????"`-4$$$$$$$$$$$$F $$$$$$$$$$$$F MMMbx
          $$$"   $$$F ;%fF              ;$$$$$$$$$$$P J$$$$$$$$$$$$$ ?MMMM
          $$$c,,c$$$ -;%Cj             j;$$$$$$$$$$" .`?$$$$$$$$$$$$ `MMMM
          $PF"""..zee.`%;j             "=$$$$$$$$P".dMMn "$$$$$$$$$$  MMMM
          .zed$$$$$$$$-.`'                $$$$P""  4MMMM . ?$$$$$$$$  MMMM
       .z$$$$P",$$$$$$b.`.     _...       `""      MMMMh $c "$$$$$$$  MMMM
   .. ??$$$$$ z$P ??$$$$$$eer";)););.              MMMMM ?$b `$$$$$F xMMMM
   $$$c. `?$$.$$ dF  ?$$$$$P :);:)>;'             xMMMMM.`$$b ?$$$$'.`"TMM
  d""?$$$c  $$$$.?b. 4$$$$$$c,`'`.,d'         ,u  MMMMMMM."$$b4$$$' MMM. "
 4F   $$$$$.`$$$$=",e$$$$$$$$$$$$$",        .mM" JMPTTMMMM."$$$$$" dMMMMMh
 $L   $$$$$F $$$$$$$PF"z$$$$$$$$P.;"      .dMMP ,P .dhx.'"4x ?$$" xMMMMMMM
4  "ee$$$$$$  $$$$$F ."??$$$$$P" "       .MMMM  " -MMMMMMn.   ?$ xMMMMMMMM
`?,z$$$$$$$$  4$$$$b$$$$c,,.            .MMMMM .nM MMMMMMMMMhx ? MMMMMMMMM
  `"?$$$$$$$b  3$$$$$$$$$$$$            dMMMM> MMM 4MMMMMMMMMMr  4MMMMMMMM
       ""??"" . $$$$$$$$$$$$           dMMMMMMMMMM 'MMMMMMMMMMM. 4MMMMMMMM
             4$$$$$$$????$$$$.        dMMMMMMMMMMM> MMMMMMMMMMMM 4MMMMMMMM
             4$$" 3$$$$be. "?$b.      `MMMMMMMMMMM> 4MMMMMMMMMMM JMMMMMMMM
             J$$. J$$"3$$$$bc. "c     :MMMMMMMMMMMh  MMMMMMMMMMMMMMMMMMMMM
            z$$$$$$$b.d"  3$$$$ `$.   4MMMMMMMMMMMM  MMMMMMMMMMMMMMMMMMMMM
          .J$$$$$c`?$$$   4$$$$L ?$   4MMMMMMMMMMMM  MMMMMMMMMMMMMMMMMMMMM
          d$$$$$$$b ?$$   d$$$$$ JP   4MMMMMMMMMMMM  MMMMMMMMMMMMMMMMMMMMM 
''')

print("Welcome to the trasure island")
print("you have to find and save bobi !")
choose_way=input("where would you like to move ? right or left ").lower()
if choose_way=="left":
    swim=input("would you like to wait the boat or swim ? type wait or swim ").lower()
    if swim=="swim":
         print("Game over!")
    else:
         door=input("which door would you like to use ? Red,Blue or Yellow ").lower()
         if door=="red":
            print("Game over!")
         elif door=="blue":
            print("Game over")
         elif door=="yellow":
            print("you win, you got bobi")
 
else:
    print("Game over!")
 