import Marvellos_list

def main():
    Data = []

    Size = int(input("Enter number of elements :"))

    print("Please enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Ans = Marvellos_list.Summation(Data)

    print("Summation is :",Ans)

if(__name__ == "__main__"):
    main()
    