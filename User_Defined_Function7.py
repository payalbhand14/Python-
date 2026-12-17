def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))

    Result =   Addition(Value1,Value2)
    print("Addition is :",Result)

    Result =   Substraction(Value1,Value2)
    print("substraction is :",Result)

if __name__ == "__main__":                                              
    main()
