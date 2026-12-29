Odd = lambda num : list(filter(lambda L : L % 2 != 0, num))

def main():
    numbers =list(map(int,input("Enter numbers separatred by space:").split()))

    Result = Odd(numbers)

    print("Odd numbers in the list are :", Result)

if __name__ == "__main__":
    main()    