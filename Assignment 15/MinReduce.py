from functools import reduce

Minimum = lambda num : reduce(lambda L1 ,L2 : L1 if L1 < L2 else L2 ,num)

def main():
    number = list(map(int, input("Enter numbers separated by space :").split()))

    Result = Minimum(number)

    print("Minimum number is :",Result)

if __name__ == "__main__":
    main()    