CountEven = lambda num : len(list(filter(lambda no : no % 2 == 0 , num)))

def main():
    number = list(map(int , input("Enter number separated by space :").split()))

    Result = CountEven(number)

    print("Count of even number :",Result)

if __name__ == "__main__":
    main()    