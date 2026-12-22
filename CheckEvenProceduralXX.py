def CheckEven(No):
    if(No % 2 == 0):
        return True

    else:
        return False

Result = CheckEven(11)

if Result == True :
    print("It is even number")

else:
    print("It is odd number")
