def Summation(Values):
    Sum = 0
    
    for X in Values:
        Sum = Sum + X
    
    print("summation is :",Sum)


def main():
    Data = []

    Size = int(input("Enter number of elements :"))

    print("Please enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)

if(__name__ == "__main__"):
    main()
    