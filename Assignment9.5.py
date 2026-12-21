def CheckNumber(No):

   if((No % 3) == 0 and (No % 5)== 0):
    print("Divisible by 3 and 5")
  

   else:
    print(" not divisibleby 3 and 5")

x = int(input("Enter number:"))
CheckNumber(x)



