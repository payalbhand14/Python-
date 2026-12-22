def Summation(Values):
    print("values form summation function : ",Values)
    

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
    