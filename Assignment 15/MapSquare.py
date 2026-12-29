Square = lambda num : list(map(lambda L : L % 2 == 0 , num ))

def main():
    number = list(map(int,input("Enter number separated by space :").split()))

    Result = Square(number)

    print("Square of list number :",Result)

if __name__ == "__main__":
    main()    