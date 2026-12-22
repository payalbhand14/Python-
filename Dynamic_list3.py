
def main():
    Data = []

    Size = int(input("Enter number of elements :"))

    print("Please enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Sum = 0

    for X in Data:
        Sum = Sum + X

    print("summation is :",Sum)

if(__name__ == "__main__"):
    main()
    