Even = lambda num : list(filter(lambda L : L % 2 == 0 , num ))

def main():
    number = list(map(int,input("Enter number separated by space :").split()))

    Result = Even(number)

    print("Even number in the list :",Result)

if __name__ == "__main__":
    main()