import Arithmatic

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))

    Result = Arithmatic.Addition(Value1,Value2)
    print("Addition is :",Result)

    Result = Arithmatic.Substraction(Value1,Value2)
    print("substraction is :",Result)

if __name__ == "__main__":                                              
    main()


