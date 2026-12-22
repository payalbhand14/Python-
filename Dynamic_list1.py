
def main():
    Data = []

    Size = int(input("Enter number of elements :"))

    print("Please enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User enter data :",Data)    

if(__name__ == "__main__"):
    main()
    